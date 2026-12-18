<<<<<<< HEAD
# Pusako.AI

Pusako.AI adalah platform literasi warisan Minangkabau berbantuan AI yang dirancang untuk membantu pengguna mengenal dan memahami budaya serta pengetahuan lokal.

## Tujuan Proyek

Menyiapkan platform digital yang mendukung literasi warisan Minangkabau dan menjadi dasar untuk eksplorasi solusi berbasis AI selama hackathon.

## Struktur Folder

```text
pusako-ai/
├── ai-service/
│   ├── app/        # API FastAPI dan modul ekstraksi
│   ├── tests/      # Unit test AI service
│   ├── venv/       # Virtual environment lokal
│   ├── .env        # Konfigurasi lokal, tidak di-commit
│   └── requirements.txt
├── frontend/   # Pekerjaan frontend
├── backend/    # Pekerjaan backend
├── docs/       # Dokumentasi dan integrasi
├── assets/     # Aset visual dan referensi bersama
├── README.md
└── .gitignore
```

## Pembagian Tugas

- **Syoffi — Frontend Developer:** mengerjakan antarmuka dan pengalaman pengguna di `frontend/`.
- **Gibran — Backend Developer:** mengerjakan sisi backend di `backend/`.
- **Zahra — AI Engineer:** mengerjakan komponen layanan AI di `ai-service/`.
- **Adli — Dokumentasi dan Integrasi:** menyiapkan dokumentasi serta membantu integrasi melalui `docs/`.
- **Bersama:** menyimpan aset visual dan referensi proyek di `assets/`.

## Rencana Teknologi

Teknologi berikut masih berupa rencana awal dan belum final. Pilihan akhir akan disepakati selama hackathon.

- **Frontend:** JavaScript atau TypeScript dengan framework web yang akan ditentukan.
- **Backend:** Node.js dengan framework yang akan ditentukan.
- **AI service:** Python dengan framework atau pustaka yang akan ditentukan.
- **Kolaborasi dan dokumentasi:** GitHub dan Markdown.

## Menjalankan AI Service

Jalankan perintah berikut dari PowerShell di root repository:

```powershell
Set-Location ai-service
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Salin `.env.example` menjadi `.env` hanya saat menyiapkan konfigurasi lokal baru, lalu isi nilai konfigurasi secara lokal. Jangan commit `.env`.

Jalankan API dan unit test dari dalam `ai-service/`:

```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8080
python -m unittest discover -s tests -v
```

Swagger UI tersedia di `http://127.0.0.1:8080/docs`.
=======
# tadasak
tessss
>>>>>>> origin/feature/zahra
