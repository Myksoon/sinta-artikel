# sinta-artikel

Skill Claude untuk menulis, menyunting, dan memeriksa artikel ilmiah berbahasa Indonesia agar sesuai gaya
jurnal terakreditasi **SINTA 1 dan SINTA 2**.

Skill ini disusun dari pengukuran 24 artikel SINTA 1–2 terbitan 2024–2026 dari enam jurnal: Jurnal Konstitusi,
Jurnal Pengolahan Hasil Perikanan Indonesia (JPHPI), Amerta Nutrition, JTIIK, Jurnal Penyuluhan, dan Jurnal Ilmu
Manajemen. Yang diukur antara lain struktur bagian, panjang abstrak, gaya sitasi, panjang kalimat, pemakaian
kalimat pasif, kata ganti, kata penghubung, ejaan, dan frasa yang khas tulisan AI.

## Isi repo

```
sinta-artikel/                 folder skill (inilah yang dipasang ke Claude)
├── SKILL.md                   alur kerja, rumus tiap bagian, target angka, aturan bahasa
├── references/
│   ├── struktur.md            lima pola struktur artikel
│   ├── pola-kalimat.md        bank kalimat per bagian + contoh sebelum/sesudah
│   ├── bahasa.md              ejaan KBBI/EYD, istilah asing, frasa AI dan penggantinya
│   ├── sitasi.md              APA 7, Harvard (JTIIK), superskrip (Amerta), catatan kaki (Konstitusi)
│   ├── target-angka.md        angka lengkap korpus per jurnal
│   └── contoh-artikel/        tiga contoh artikel yang lulus pemeriksa
├── scripts/cek_gaya.py        pemeriksa otomatis struktur dan bahasa
└── evals/                     tiga kasus uji (informatika, manajemen, hukum)
tools/ukur_korpus.py           skrip yang dipakai untuk mengukur korpus
docs/metrik-korpus.json        hasil pengukuran 24 artikel (angka saja, tanpa teks artikel)
```

Teks dan PDF artikel jurnal tidak disertakan karena hak ciptanya milik penulis dan penerbit masing-masing.

## Memasang skill

- **Claude.ai / aplikasi Claude:** buat file zip dari folder `sinta-artikel/` (atau pakai file `.skill` dari rilis),
  lalu unggah di pengaturan skill.
- **Claude Code:** salin folder `sinta-artikel/` ke `~/.claude/skills/`.

Setelah terpasang, skill dipakai otomatis saat kamu meminta artikel jurnal, abstrak, atau minta tulisan ilmiah
dibuat "lebih proper" atau "sesuai SINTA".

## Memakai pemeriksa tanpa Claude

```bash
python3 sinta-artikel/scripts/cek_gaya.py artikel.md                # .md, .txt, atau .docx
python3 sinta-artikel/scripts/cek_gaya.py artikel.md --jenis hukum  # artikel hukum normatif
python3 sinta-artikel/scripts/cek_gaya.py artikel.md --json         # keluaran JSON
```

Setiap butir diberi status LULUS, PERINGATAN, atau GAGAL. Targetnya tidak ada GAGAL dan paling banyak tiga
PERINGATAN. Pemeriksa sengaja lebih ketat daripada rata-rata jurnal: dari 24 artikel korpus, 2 lulus penuh,
14 perlu perbaikan kecil, dan 8 gagal (kebanyakan karena kesalahan nyata, seperti bagian Metode yang hilang).
`python-docx` dipakai bila terpasang untuk membaca `.docx`; selain itu tidak ada dependensi.

## Hasil uji

| Kasus uji | Hasil pemeriksa |
| --- | --- |
| Artikel informatika gaya JTIIK | LULUS, 1 peringatan |
| Artikel manajemen berhipotesis gaya JIM | LULUS, 2 peringatan |
| Artikel hukum normatif gaya Jurnal Konstitusi | LULUS, 2 peringatan |
| Tulisan Claude tanpa skill (pembanding) | GAGAL di 8 butir |

Data penelitian di contoh dan kasus uji adalah data uji, bukan hasil penelitian nyata. Rujukannya nyata.

## Lisensi

MIT. Lihat berkas `LICENSE`.

## Batasan

- Angka target berasal dari teks hasil ekstraksi PDF, jadi anggap sebagai perkiraan.
- Templat jurnal tujuan selalu lebih utama daripada pola umum di skill ini.
- Skill ini melarang Claude mengarang rujukan. Rujukan tetap harus dicek oleh penulis.
