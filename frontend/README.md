# Pusako.AI — frontend

Frontend React + Vite untuk prototype Pusako.AI. Implementasi mencakup design system,
navigasi global, Beranda, Ranji, Harato Saya, Ruang Musyawarah, Kamus Adat, dan Arsip Kaum.

## Menjalankan aplikasi

```sh
npm install
npm run dev
```

## Struktur sumber

- `src/components/layout/` — Navbar dan Footer.
- `src/components/ui/` — komponen antarmuka yang dapat digunakan ulang.
- `src/data/` — konten presentasi dan data simulasi.
- `src/pages/` — halaman Beranda dan fitur prototype.
- `src/services/` — client HTTP yang tersedia untuk integrasi API.

Data contoh pada halaman fitur ditandai sebagai draf dan tidak dikirim ke backend atau AI.
Client API tetap tersedia dan tidak diubah.
