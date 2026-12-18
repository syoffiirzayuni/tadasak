import json
import os
import requests
import unittest
from unittest.mock import Mock, patch

from app.prompts import EXTRACTION_SYSTEM_INSTRUCTION
from app.schemas import ExtractionResponse
from app.services.extraction import (
    ExtractionConfigurationError,
    InvalidOllamaResponseError,
    OllamaAPIError,
    extract_story,
)


class ExtractionServiceTests(unittest.TestCase):
    def run_mocked_extraction(self, story: str, payload: dict) -> ExtractionResponse:
        fake_response = Mock()
        fake_response.json.return_value = {
            "message": {"content": json.dumps(payload)}
        }
        with (
            patch.dict(
                os.environ,
                {
                    "OLLAMA_BASE_URL": "http://ollama.test:11434",
                    "OLLAMA_MODEL": "qwen3:4b",
                },
            ),
            patch(
                "app.services.extraction.requests.post",
                return_value=fake_response,
            ) as post_mock,
        ):
            result = extract_story(story)

        call = post_mock.call_args
        self.assertEqual(call.args[0], "http://ollama.test:11434/api/chat")
        self.assertEqual(call.kwargs["json"]["model"], "qwen3:4b")
        self.assertFalse(call.kwargs["json"]["think"])
        self.assertEqual(call.kwargs["json"]["messages"][1]["content"], story)
        self.assertEqual(
            call.kwargs["json"]["messages"][0]["content"],
            EXTRACTION_SYSTEM_INSTRUCTION,
        )
        self.assertFalse(call.kwargs["json"]["stream"])
        return result

    def test_rina_story_separates_relationship_origin_and_management(self) -> None:
        story = (
            "Nama saya Rina. Ibu saya bernama Siti dan ayah saya bernama Budi. "
            "Ibu saya memiliki sebidang sawah yang diwariskan oleh orang tuanya. "
            "Sawah tersebut saat ini dikelola oleh keluarga kami. "
            "Saya belum mengetahui apakah sawah tersebut termasuk harta pusaka "
            "tinggi atau harta pusaka rendah."
        )
        result = self.run_mocked_extraction(
            story,
            {
                "people": [
                    {
                        "person_id": "p1",
                        "name": "Rina",
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "Nama saya Rina."}],
                    },
                    {
                        "person_id": "p2",
                        "name": "Siti",
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "Ibu saya bernama Siti"}],
                    },
                    {
                        "person_id": "p3",
                        "name": "Budi",
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "ayah saya bernama Budi"}],
                    },
                ],
                "relationships": [
                    {
                        "person_a_id": "p1",
                        "person_b_id": "p2",
                        "description": "Siti adalah ibu Rina.",
                        "evidence": [{"quote": "Ibu saya bernama Siti"}],
                    },
                    {
                        "person_a_id": "p1",
                        "person_b_id": "p3",
                        "description": "Budi adalah ayah Rina.",
                        "evidence": [{"quote": "ayah saya bernama Budi"}],
                    },
                ],
                "assets": [
                    {
                        "asset_id": "a1",
                        "name": "sawah",
                        "asset_type": "sawah",
                        "origin": "diwariskan oleh orang tua Siti; nama mereka tidak disebutkan",
                        "ownership_statement": "Pengguna menyatakan sawah dimiliki oleh Ibu (Siti).",
                        "user_reported_classification": None,
                        "evidence": [
                            {"quote": "Ibu saya bernama Siti"},
                            {
                                "quote": (
                                    "Ibu saya memiliki sebidang sawah yang "
                                    "diwariskan oleh orang tuanya."
                                )
                            },
                            {
                                "quote": (
                                    "Saya belum mengetahui apakah sawah tersebut "
                                    "termasuk harta pusaka tinggi atau harta pusaka rendah."
                                )
                            },
                        ],
                    }
                ],
                "reported_facts": [
                    {
                        "category": "ownership",
                        "statement": "Pengguna menyatakan sawah dimiliki oleh ibunya, Siti.",
                        "evidence": [
                            {
                                "quote": (
                                    "Ibu saya memiliki sebidang sawah yang "
                                    "diwariskan oleh orang tuanya."
                                )
                            }
                        ],
                    },
                    {
                        "category": "origin",
                        "statement": "Sawah diwariskan oleh orang tua Siti; identitas mereka tidak disebutkan.",
                        "evidence": [
                            {"quote": "Ibu saya bernama Siti"},
                            {
                                "quote": (
                                    "Ibu saya memiliki sebidang sawah yang "
                                    "diwariskan oleh orang tuanya."
                                )
                            }
                        ],
                    },
                    {
                        "category": "asset",
                        "statement": "Keluarga pengguna saat ini mengelola sawah.",
                        "evidence": [
                            {
                                "quote": "Sawah tersebut saat ini dikelola oleh keluarga kami."
                            }
                        ],
                    },
                ],
                "interpretations": [
                    {
                        "statement": "Klasifikasi pusaka sawah belum dapat dipastikan dari cerita ini.",
                        "evidence": [
                            {
                                "quote": (
                                    "Saya belum mengetahui apakah sawah tersebut "
                                    "termasuk harta pusaka tinggi atau harta pusaka rendah."
                                )
                            }
                        ],
                    }
                ],
                "conflicts": [],
                "clarification_questions": [
                    {
                        "question": "Siapa nama orang tua Siti yang mewariskan sawah tersebut?",
                        "related_to": "a1",
                    },
                ],
            },
        )

        self.assertEqual(
            [person.name for person in result.people],
            ["Rina", "Siti", "Budi"],
        )
        self.assertEqual(
            [relationship.description for relationship in result.relationships],
            ["Siti adalah ibu Rina.", "Budi adalah ayah Rina."],
        )
        self.assertEqual(
            result.assets[0].origin,
            "diwariskan oleh orang tua Siti; nama mereka tidak disebutkan",
        )
        self.assertIn("Siti", result.assets[0].ownership_statement)
        self.assertIn("dimiliki", result.assets[0].ownership_statement)
        self.assertNotIn("dikelola", result.assets[0].ownership_statement)
        self.assertIsNone(result.assets[0].user_reported_classification)
        management_facts = [
            fact for fact in result.reported_facts if "mengelola" in fact.statement
        ]
        self.assertEqual(len(management_facts), 1)
        self.assertEqual(management_facts[0].category, "asset")
        self.assertFalse(
            any(
                fact.category == "ownership" and "mengelola" in fact.statement
                for fact in result.reported_facts
            )
        )
        self.assertTrue(
            all(
                evidence.quote in story
                for evidence in (
                    [item for person in result.people for item in person.evidence]
                    + [
                        item
                        for relationship in result.relationships
                        for item in relationship.evidence
                    ]
                    + [
                        item
                        for asset in result.assets
                        for item in asset.evidence
                    ]
                    + [
                        item
                        for fact in result.reported_facts
                        for item in fact.evidence
                    ]
                    + [
                        item
                        for interpretation in result.interpretations
                        for item in interpretation.evidence
                    ]
                )
            )
        )
        self.assertEqual(len(result.clarification_questions), 1)
        self.assertTrue(
            any(
                "orang tua Siti" in item.question
                for item in result.clarification_questions
            )
        )
        self.assertFalse(
            any(
                "siapa pemilik" in item.question.lower()
                or "siapa yang mengelola" in item.question.lower()
                or "apakah sawah tersebut termasuk harta pusaka" in item.question.lower()
                for item in result.clarification_questions
            )
        )

    def test_prompt_covers_unknowns_and_separates_management_from_ownership(self) -> None:
        required_guidance = (
            "Relasi keluarga yang disebut eksplisit WAJIB masuk relationships",
            "Jangan biarkan ownership_statement null",
            "merujuk ke Ibu/Siti",
            "origin \"diwariskan oleh orang tua Siti\"",
            "bukan hanya reported_facts",
            "assets[0].origin WAJIB",
            "assets[0].ownership_statement",
            "\"diwariskan\" berarti origin diisi, bukan null",
            "berkategori asset, tidak pernah",
            "Hapus pertanyaan bila",
            "tanyakan nama mereka",
            "clarification_questions wajib menanyakan nama",
            "orang tua Siti; jangan menanyakan kembali klasifikasi",
            "user_reported_classification hanya diisi jika pengguna menyebut klasifikasi",
        )
        for guidance in required_guidance:
            with self.subTest(guidance=guidance):
                self.assertIn(guidance, EXTRACTION_SYSTEM_INSTRUCTION)

    def test_complete_story_extracts_people_relationship_and_asset(self) -> None:
        story = (
            "Saya Sari dari suku Koto. Ibu saya bernama Ani. "
            "Saya menerima sawah dari Ibu; sawah itu milik keluarga."
        )
        result = self.run_mocked_extraction(
            story,
            {
                "people": [
                    {
                        "person_id": "p1",
                        "name": "Sari",
                        "clan_or_tribe": "Koto",
                        "evidence": [{"quote": "Saya Sari dari suku Koto."}],
                    },
                    {
                        "person_id": "p2",
                        "name": "Ani",
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "Ibu saya bernama Ani."}],
                    },
                ],
                "relationships": [
                    {
                        "person_a_id": "p1",
                        "person_b_id": "p2",
                        "description": "Ani adalah ibu Sari.",
                        "evidence": [{"quote": "Ibu saya bernama Ani."}],
                    }
                ],
                "assets": [
                    {
                        "asset_id": "a1",
                        "name": "sawah",
                        "asset_type": "sawah",
                        "origin": "diterima dari ibu",
                        "ownership_statement": "milik keluarga",
                        "user_reported_classification": None,
                        "evidence": [
                            {"quote": "Saya menerima sawah dari Ibu;"},
                            {"quote": "sawah itu milik keluarga."},
                        ],
                    }
                ],
                "reported_facts": [
                    {
                        "category": "origin",
                        "statement": "Pengguna menyatakan menerima sawah dari ibu.",
                        "evidence": [{"quote": "Saya menerima sawah dari Ibu;"}],
                    }
                ],
                "interpretations": [],
                "conflicts": [],
                "clarification_questions": [],
            },
        )

        self.assertEqual(result.people[0].clan_or_tribe, "Koto")
        self.assertEqual(result.relationships[0].person_b_id, "p2")
        self.assertEqual(result.assets[0].ownership_statement, "milik keluarga")

    def test_incomplete_story_returns_unknowns_and_questions(self) -> None:
        story = "Saya memiliki sawah."
        result = self.run_mocked_extraction(
            story,
            {
                "people": [
                    {
                        "person_id": "p1",
                        "name": None,
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "Saya"}],
                    }
                ],
                "relationships": [],
                "assets": [
                    {
                        "asset_id": "a1",
                        "name": "sawah",
                        "asset_type": "sawah",
                        "origin": None,
                        "ownership_statement": "dimiliki pengguna",
                        "user_reported_classification": None,
                        "evidence": [{"quote": "Saya memiliki sawah."}],
                    }
                ],
                "reported_facts": [],
                "interpretations": [],
                "conflicts": [],
                "clarification_questions": [
                    {
                        "question": "Bagaimana asal-usul sawah tersebut?",
                        "related_to": "a1",
                    }
                ],
            },
        )

        self.assertIsNone(result.people[0].name)
        self.assertIsNone(result.assets[0].origin)
        self.assertTrue(result.clarification_questions)

    def test_ambiguous_story_is_marked_uncertain(self) -> None:
        story = "Sawah itu dikelola mamak saya, mungkin atas nama ibu."
        result = self.run_mocked_extraction(
            story,
            {
                "people": [
                    {
                        "person_id": "p1",
                        "name": None,
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "mamak saya"}],
                    },
                    {
                        "person_id": "p2",
                        "name": None,
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "ibu"}],
                    },
                ],
                "relationships": [],
                "assets": [
                    {
                        "asset_id": "a1",
                        "name": "sawah",
                        "asset_type": "sawah",
                        "origin": None,
                        "ownership_statement": "mungkin atas nama ibu",
                        "user_reported_classification": None,
                        "evidence": [{"quote": story}],
                    }
                ],
                "reported_facts": [],
                "interpretations": [
                    {
                        "statement": "Keterangan kepemilikan belum pasti.",
                        "evidence": [{"quote": story}],
                    }
                ],
                "conflicts": [],
                "clarification_questions": [
                    {
                        "question": "Siapa yang tercatat sebagai pemilik sawah?",
                        "related_to": "a1",
                    }
                ],
            },
        )

        self.assertIn("mungkin", result.assets[0].ownership_statement)
        self.assertTrue(result.interpretations)
        self.assertFalse(result.conflicts)

    def test_conflicting_story_preserves_both_claims(self) -> None:
        story = (
            "Sawah itu dibeli oleh ibu saya. "
            "Keluarga lain mengatakan sawah itu diwariskan nenek."
        )
        result = self.run_mocked_extraction(
            story,
            {
                "people": [
                    {
                        "person_id": "p1",
                        "name": None,
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "ibu saya"}],
                    },
                    {
                        "person_id": "p2",
                        "name": None,
                        "clan_or_tribe": None,
                        "evidence": [{"quote": "nenek"}],
                    },
                ],
                "relationships": [],
                "assets": [
                    {
                        "asset_id": "a1",
                        "name": "sawah",
                        "asset_type": "sawah",
                        "origin": None,
                        "ownership_statement": None,
                        "user_reported_classification": None,
                        "evidence": [
                            {"quote": "Sawah itu dibeli oleh ibu saya."},
                            {"quote": "sawah itu diwariskan nenek."},
                        ],
                    }
                ],
                "reported_facts": [
                    {
                        "category": "origin",
                        "statement": "Sawah disebut dibeli oleh ibu.",
                        "evidence": [{"quote": "Sawah itu dibeli oleh ibu saya."}],
                    },
                    {
                        "category": "origin",
                        "statement": "Sawah disebut diwariskan nenek.",
                        "evidence": [{"quote": "sawah itu diwariskan nenek."}],
                    },
                ],
                "interpretations": [],
                "conflicts": [
                    {
                        "topic": "Asal-usul sawah",
                        "claim_a": "Sawah dibeli oleh ibu.",
                        "evidence_a": [{"quote": "Sawah itu dibeli oleh ibu saya."}],
                        "claim_b": "Sawah diwariskan nenek.",
                        "evidence_b": [{"quote": "sawah itu diwariskan nenek."}],
                    }
                ],
                "clarification_questions": [
                    {
                        "question": "Apakah ada cerita atau dokumen lain tentang asal sawah?",
                        "related_to": "a1",
                    }
                ],
            },
        )

        self.assertEqual(len(result.conflicts), 1)
        self.assertEqual(len(result.conflicts[0].evidence_a), 1)
        self.assertEqual(len(result.conflicts[0].evidence_b), 1)

    def test_evidence_must_be_present_in_the_story(self) -> None:
        story = "Saya memiliki sawah."
        payload = {
            "people": [],
            "relationships": [],
            "assets": [
                {
                    "asset_id": "a1",
                    "name": "sawah",
                    "asset_type": None,
                    "origin": None,
                    "ownership_statement": None,
                    "user_reported_classification": None,
                    "evidence": [{"quote": "Saya memiliki kebun."}],
                }
            ],
            "reported_facts": [],
            "interpretations": [],
            "conflicts": [],
            "clarification_questions": [],
        }
        fake_response = Mock()
        fake_response.json.return_value = {
            "message": {"content": json.dumps(payload)}
        }
        with (
            patch.dict(
                os.environ,
                {
                    "OLLAMA_BASE_URL": "http://ollama.test:11434",
                    "OLLAMA_MODEL": "qwen3:4b",
                },
            ),
            patch(
                "app.services.extraction.requests.post",
                return_value=fake_response,
            ) as post_mock,
        ):
            with self.assertRaises(InvalidOllamaResponseError):
                extract_story(story)
        post_mock.assert_called_once()

    def test_missing_ollama_model_is_reported_without_request(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            with patch("app.services.extraction.requests.post") as post_mock:
                with self.assertRaises(ExtractionConfigurationError):
                    extract_story("Saya memiliki sawah.")
        post_mock.assert_not_called()

    def test_ollama_http_error_raises_api_error(self) -> None:
        fake_response = Mock()
        fake_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
            "502 Server Error: test failure"
        )
        with (
            patch.dict(
                os.environ,
                {
                    "OLLAMA_BASE_URL": "http://ollama.test:11434",
                    "OLLAMA_MODEL": "qwen3:4b",
                },
            ),
            patch(
                "app.services.extraction.requests.post",
                return_value=fake_response,
            ) as post_mock,
        ):
            with self.assertRaises(OllamaAPIError):
                extract_story("Cerita sintetis untuk pengujian.")
        post_mock.assert_called_once()

    def test_ollama_response_without_content_is_invalid(self) -> None:
        fake_response = Mock()
        fake_response.json.return_value = {"message": {"content": ""}}
        with (
            patch.dict(
                os.environ,
                {
                    "OLLAMA_BASE_URL": "http://ollama.test:11434",
                    "OLLAMA_MODEL": "qwen3:4b",
                },
            ),
            patch(
                "app.services.extraction.requests.post",
                return_value=fake_response,
            ) as post_mock,
        ):
            with self.assertRaises(InvalidOllamaResponseError):
                extract_story("Cerita sintetis untuk pengujian.")
        post_mock.assert_called_once()

    def test_response_model_validation_is_preserved(self) -> None:
        invalid_payload = {"people": [{"person_id": "invalid"}]}
        fake_response = Mock()
        fake_response.json.return_value = {
            "message": {"content": json.dumps(invalid_payload)}
        }
        with (
            patch.dict(
                os.environ,
                {
                    "OLLAMA_BASE_URL": "http://ollama.test:11434",
                    "OLLAMA_MODEL": "qwen3:4b",
                },
            ),
            patch(
                "app.services.extraction.requests.post",
                return_value=fake_response,
            ) as post_mock,
        ):
            with self.assertRaises(InvalidOllamaResponseError):
                extract_story("Cerita sintetis untuk pengujian.")
        post_mock.assert_called_once()


if __name__ == "__main__":
    unittest.main()