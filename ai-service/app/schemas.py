from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator


class ExtractionRequest(BaseModel):
    story: str = Field(
        min_length=1,
        max_length=12000,
        description="Cerita pengguna tentang keluarga dan harta.",
    )

    @field_validator("story")
    @classmethod
    def reject_blank_story(cls, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise ValueError("Cerita tidak boleh kosong.")
        return normalized


class Evidence(BaseModel):
    quote: str = Field(
        min_length=1,
        description="Kutipan persis dari cerita pengguna yang mendukung informasi.",
    )


class Person(BaseModel):
    person_id: str = Field(pattern=r"^p[1-9][0-9]*$")
    name: str | None = None
    clan_or_tribe: str | None = None
    evidence: list[Evidence] = Field(min_length=1)


class Relationship(BaseModel):
    person_a_id: str
    person_b_id: str
    description: str = Field(min_length=1)
    evidence: list[Evidence] = Field(min_length=1)


class Asset(BaseModel):
    asset_id: str = Field(pattern=r"^a[1-9][0-9]*$")
    name: str = Field(min_length=1)
    asset_type: str | None = None
    origin: str | None = None
    ownership_statement: str | None = None
    user_reported_classification: str | None = None
    evidence: list[Evidence] = Field(min_length=1)


class ReportedFact(BaseModel):
    category: Literal["person", "relationship", "asset", "ownership", "origin", "other"]
    statement: str = Field(min_length=1)
    evidence: list[Evidence] = Field(min_length=1)


class Interpretation(BaseModel):
    statement: str = Field(min_length=1)
    evidence: list[Evidence] = Field(min_length=1)


class Conflict(BaseModel):
    topic: str = Field(min_length=1)
    claim_a: str = Field(min_length=1)
    evidence_a: list[Evidence] = Field(min_length=1)
    claim_b: str = Field(min_length=1)
    evidence_b: list[Evidence] = Field(min_length=1)


class ClarificationQuestion(BaseModel):
    question: str = Field(min_length=1)
    related_to: str | None = None


class ExtractionResponse(BaseModel):
    people: list[Person] = Field(default_factory=list)
    relationships: list[Relationship] = Field(default_factory=list)
    assets: list[Asset] = Field(default_factory=list)
    reported_facts: list[ReportedFact] = Field(default_factory=list)
    interpretations: list[Interpretation] = Field(default_factory=list)
    conflicts: list[Conflict] = Field(default_factory=list)
    clarification_questions: list[ClarificationQuestion] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_relationship_references(self) -> "ExtractionResponse":
        person_ids = {person.person_id for person in self.people}
        if len(person_ids) != len(self.people):
            raise ValueError("person_id harus unik.")

        for relationship in self.relationships:
            if (
                relationship.person_a_id not in person_ids
                or relationship.person_b_id not in person_ids
            ):
                raise ValueError("Relasi harus merujuk pada person_id yang tersedia.")
        return self
