---
name: sinta-artikel
description: Menulis, menyunting, atau memeriksa artikel ilmiah/jurnal berbahasa Indonesia agar sesuai gaya jurnal terakreditasi SINTA 1 dan SINTA 2 (struktur IMRaD, abstrak, sitasi APA/Harvard/Vancouver/catatan kaki, bahasa baku KBBI-EYD, kalimat ilmiah impersonal). Pakai skill ini setiap kali pengguna meminta artikel ilmiah, jurnal, paper, manuskrip, artikel untuk submit ke jurnal, abstrak, pendahuluan, metode, pembahasan, atau kesimpulan artikel, atau minta tulisan ilmiahnya dibuat "lebih jurnal", "lebih proper", "tidak terasa AI", "sesuai SINTA", termasuk bila pengguna hanya menyebut nama jurnal Indonesia (JTIIK, JIM, Jurnal Konstitusi, Amerta Nutrition, dll.) atau mengubah laporan/skripsi menjadi artikel jurnal. Juga dipakai untuk menilai draf artikel orang lain terhadap standar SINTA.
---

# sinta-artikel: artikel ilmiah gaya SINTA 1–2

Skill ini dibangun dari pengukuran 24 artikel SINTA 1–2 (2024–2026) dari enam jurnal: Jurnal Konstitusi,
JPHPI, Amerta Nutrition, JTIIK, Jurnal Penyuluhan, dan Jurnal Ilmu Manajemen. Tujuannya membuat tulisan
yang dibaca reviewer Indonesia sebagai "artikel jurnal", bukan sebagai tulisan AI atau esai populer.

Tulisan Claude tanpa panduan berbeda jauh dari korpus: kalimat terlalu pendek (rata-rata 14 kata, korpus 24),
banyak daftar berpoin, memakai "kami", tanda pisah panjang (—), dan frasa seperti "di era …", "krusial",
"lanskap", "memainkan peran", "holistik", "tidak hanya … tetapi juga". Frasa semacam itu muncul 7,5 kali
lebih sering daripada di jurnal. Reviewer dan dosen Indonesia mengenali pola ini, jadi menghindarinya
bukan soal selera, melainkan soal tulisan diterima atau tidak.

## Alur kerja

1. **Pastikan bahan nyata ada.** Artikel ilmiah berdiri di atas data dan rujukan. Kumpulkan dari pengguna:
   topik, jurnal tujuan (bila ada), data atau hasil penelitian, dan daftar rujukan. Bila pengguna tidak
   memberi hasil penelitian, jangan mengarang angka hasil: tulis kerangka dengan penanda yang jelas
   (`[isi: nilai R² dari hasil olah data]`) atau tanyakan. Bila rujukan kurang, cari rujukan nyata
   (WebSearch, Google Scholar, Garuda, DOI) atau beri penanda `[perlu rujukan]`. Jangan pernah membuat
   nama penulis, judul, tahun, atau DOI rekaan, karena satu rujukan palsu cukup untuk membuat artikel
   ditolak dan merusak nama pengguna.

2. **Tentukan pola jurnal.** Baca `references/struktur.md` dan pilih salah satu dari lima pola: umum
   (IMRaD), kuantitatif manajemen dengan hipotesis, sains laboratorium, kesehatan/gizi berabstrak
   terstruktur, atau hukum normatif. Bila pengguna menyebut jurnal tertentu, ikuti templat jurnal itu;
   templat jurnal selalu menang atas pola umum. Bila tidak disebut, pakai pola umum IMRaD dan APA 7.

3. **Tulis per bagian** dengan rumus di bawah dan bank kalimat di `references/pola-kalimat.md`.
   Untuk aturan bahasa yang rinci (ejaan, istilah asing, penghubung, pasif) baca `references/bahasa.md`.
   Untuk format sitasi dan daftar pustaka baca `references/sitasi.md`.

4. **Periksa dengan skrip** (path relatif terhadap folder skill ini), lalu perbaiki sampai lulus:
   ```bash
   python3 scripts/cek_gaya.py artikel.md            # atau .docx / .txt
   python3 scripts/cek_gaya.py artikel.md --jenis hukum   # artikel hukum normatif
   ```
   Targetnya: tidak ada GAGAL dan paling banyak 3 PERINGATAN. Peringatan yang wajar dan cukup
   dijelaskan ke pengguna: A1 bila jurnal tujuan hanya meminta abstract bahasa Inggris (misalnya JIM),
   dan D2 bila rujukan dari pengguna memang banyak yang lama (sarankan menambah rujukan baru, jangan
   mengarangnya). Catatan kaki Markdown (`[^1]` dan baris `[^1]: …`) dikenali skrip.
   Skrip ini sengaja lebih ketat daripada rata-rata korpus: dari 24 artikel SINTA, 2 lulus penuh,
   14 perlu perbaikan kecil, dan 8 gagal, sebagian besar karena kesalahan nyata seperti bagian Metode
   yang hilang atau daftar berpoin di kesimpulan. Tujuannya tulisan yang bersih, bukan sekadar
   setara dengan rata-rata.

5. **Serahkan** dalam format yang diminta. Sebutkan hasil pemeriksaan singkat dan daftar penanda yang
   masih harus diisi pengguna (data, rujukan, nama instansi).

## Rumus tiap bagian

**Judul.** 10–20 kata, menyebut variabel/objek, metode bila khas, dan lokasi/objek penelitian.
Contoh bentuk: "Pengaruh X terhadap Y dengan Z sebagai Variabel Mediasi pada Karyawan PT A". Huruf kapital
di awal kata kecuali kata tugas. Tanpa titik di akhir.

**Abstrak.** Satu paragraf, 150–250 kata, urutan tetap: tujuan ("Penelitian ini bertujuan menganalisis …"),
metode (pendekatan, sampel, alat analisis), hasil dengan angka (persentase, koefisien, p-value, nilai
terbaik), lalu satu kalimat makna temuan. Abstrak tidak memuat sitasi dan tidak memuji temuan sendiri
("wawasan berharga", "kontribusi besar"). Diikuti "Kata kunci:" berisi 3–6 istilah. Abstract bahasa
Inggris adalah terjemahan setia, bukan ringkasan baru.

**Pendahuluan** (400–1.500 kata, tanpa subjudul kecuali jurnal hukum). Alurnya seperti corong:
1. Buka dengan kondisi nyata berangka dan bersumber (BPS, WHO, laporan perusahaan, data lapangan),
   bukan pernyataan umum tentang zaman atau globalisasi.
2. Sempitkan ke masalah: mengapa kondisi itu menjadi persoalan bagi objek penelitian.
3. Teori dan definisi variabel menurut ahli, lalu hasil penelitian terdahulu, terutama yang saling
   bertentangan ("X (2021) menemukan …, sedangkan Y (2023) justru …").
4. Satu kalimat kebaruan: "Kebaruan penelitian ini terletak pada …".
5. Satu kalimat tujuan di akhir: "Berdasarkan uraian tersebut, penelitian ini bertujuan menganalisis …".
Hampir setiap klaim fakta diberi rujukan di akhir kalimat (korpus APA/Harvard: 12–44 sitasi per
1.000 kata Pendahuluan).

**Metode.** Ditulis pasif, urut: jenis/pendekatan penelitian; lokasi dan waktu; populasi, kriteria, dan
jumlah sampel (atau bahan dan alat, atau dataset dan sumbernya); teknik pengumpulan data; instrumen dan
skala; teknik analisis beserta perangkat lunak dan versinya. Rumus ditulis sebagai persamaan bernomor bila
memang perlu. Tidak memuat hasil.

**Hasil dan Pembahasan** (digabung di 5 dari 6 jurnal korpus). Setiap temuan mengikuti siklus:
rujuk tabel/gambar → sebut angka → tafsirkan → bandingkan dengan penelitian lain dan teori → jelaskan
sebab bila berbeda. Contoh bentuk: "Berdasarkan Tabel 3, … dengan p-value sebesar 0,001, sehingga H1
diterima. Hal ini menunjukkan bahwa … Temuan ini sejalan dengan penelitian X (2022) yang …". Subjudul
boleh dipakai per temuan atau per hipotesis. Tabel dan gambar diberi nomor dan judul (judul tabel di atas,
judul gambar di bawah) dan selalu dirujuk di teks sebelum dibahas.

**Kesimpulan.** Satu atau dua paragraf prosa (60–400 kata). Menjawab tujuan secara langsung, mengulang
temuan kunci dengan angka penting, tanpa sitasi dan tanpa informasi baru. Lalu satu-dua kalimat saran
praktis dan keterbatasan/saran penelitian lanjutan. Tidak memakai daftar berpoin.

**Daftar pustaka.** Umumnya 20–65 entri (minimal 15 untuk artikel pendek), mayoritas terbitan 10 tahun
terakhir (kecuali buku dan putusan klasik di bidang hukum), sebanyak mungkin ber-DOI. Setiap rujukan di
teks ada di daftar pustaka dan sebaliknya.

## Target angka bahasa (badan artikel)

Rentang ini adalah persentil ke-10 sampai ke-90 korpus. Skrip memeriksanya otomatis.

| Ukuran | Target | Catatan korpus |
| --- | --- | --- |
| Rata-rata kata per kalimat | 19–32 | median 24; Jurnal Konstitusi 30 |
| Kalimat di bawah 12 kata | ≤ 25% | median 11% |
| Rasio kata kerja pasif di- : aktif me- | 0,28–1,2 | median 0,42; lab bisa 1,8 |
| "penelitian ini" per 1.000 kata | 0,4–5,5 | median 2,3 |
| "sehingga" per 1.000 kata | 0,5–5 | median 2,2 |
| Frasa khas AI per 1.000 kata (daftar di skrip) | ≤ 3 | median 1,7; maksimum 3,2 |
| "kami/saya/kita" | 0 | hampir hanya di ucapan terima kasih |
| Tanda pisah panjang (—) | 0 | median 0 |
| Baris berpoin di badan artikel | ≈ 0 | 0,07 per 1.000 kata |

## Aturan bahasa paling penting

Penjelasan dan contoh lengkap ada di `references/bahasa.md`. Ringkasnya:

- **Impersonal.** Subjek kalimat adalah penelitian, data, variabel, atau temuan, bukan "kami" atau
  "saya". Pakai pasif untuk prosedur ("Data dikumpulkan melalui …") dan "penelitian ini" secukupnya.
- **Kalimat utuh dan padat.** Satu kalimat boleh memuat klaim, alasan, dan rujukan sekaligus, disambung
  "yang", "sehingga", "karena", "serta", "dengan". Jangan memecah gagasan menjadi deretan kalimat
  pendek. Sebaliknya, kalimat di atas 45 kata sebaiknya dipecah.
- **Penghubung khas korpus.** Sambung antarkalimat dengan "Hal ini …", "… tersebut", "Selain itu,",
  "Oleh karena itu,", "Dengan demikian,", "Sementara itu,". Jangan memulai kalimat dengan "Sehingga",
  "Dan", atau "Tetapi".
- **Awas "sehingga" berlebihan.** Saat meniru gaya ini, Claude cenderung menyambung hampir setiap
  akibat dengan "sehingga" (uji coba: 5,5–8 per 1.000 kata, korpus median 2,2). Ganti sebagian dengan
  "yang membuat …", "yang berarti …", "akibatnya …", "karena itu …", "Oleh karena itu, …", atau pecah
  menjadi dua kalimat. Hal yang sama berlaku untuk "penelitian ini" dan "tidak hanya … tetapi juga".
- **Prosa, bukan daftar.** Tujuan, hipotesis, temuan, saran, dan kesimpulan ditulis sebagai paragraf.
  Daftar hanya untuk rumusan masalah (gaya hukum) atau langkah prosedur yang memang berurutan.
- **Tanpa frasa khas AI**, antara lain: di era …, lanskap, krusial, esensial, memainkan peran, holistik,
  komprehensif, menyoroti, menggarisbawahi, wawasan berharga, secara keseluruhan, pada akhirnya,
  menariknya, lebih dari sekadar, tidak hanya … tetapi juga, semakin kompleks/ketat. Ganti dengan kata
  yang lebih spesifik atau hapus.
- **Tanda baca.** Tanpa tanda pisah panjang (—) dan tanpa tanda seru. Titik dua hanya untuk rincian
  formal. Tanda kurung untuk sitasi, singkatan, padanan istilah, dan nilai statistik.
- **Istilah asing** dimiringkan dan, pada penyebutan pertama, diberi padanan: "dependensi jangka panjang
  (*long-term dependencies*)". Kalimatnya tetap bahasa Indonesia.
- **Ejaan baku KBBI/EYD:** memengaruhi, analisis, risiko, praktik, aktivitas, efektivitas, objek,
  hipotesis, mengubah, di mana (lebih baik "yang"/"tempat"), di antara, sekadar, antarvariabel.
- **Angka.** Desimal memakai koma (0,312), ribuan memakai titik (1.250), satuan diberi spasi (15 menit,
  70 °C), persen tanpa spasi (88%).
- **Pagar seperlunya.** "diduga", "kemungkinan", "cenderung", "mengindikasikan" dipakai saat menafsirkan
  sebab, bukan saat melaporkan angka.

## Kesalahan yang juga ada di jurnal SINTA (jangan ditiru)

Korpus pun tidak sempurna: ada sisa petunjuk templat yang ikut terbit, sitasi dengan nama depan lengkap,
"mempengaruhi"/"analisa"/"dimana", kalimat abstrak yang diawali "Sehingga", dan sesekali "kita" atau
tanda pisah. Tirulah pola mayoritas, bukan pengecualian. Rinciannya di `references/bahasa.md`.

## Berkas pendukung

- `references/struktur.md`: lima pola struktur artikel dan templat kerangkanya, plus panjang tiap bagian.
- `references/pola-kalimat.md`: bank kalimat per bagian (pembuka, celah, tujuan, metode, hasil, pembahasan,
  kesimpulan) dan contoh sebelum-sesudah.
- `references/bahasa.md`: aturan bahasa rinci, daftar ejaan baku, frasa AI beserta penggantinya.
- `references/sitasi.md`: APA 7, Harvard (gaya JTIIK), Vancouver/superskrip (gaya Amerta), catatan kaki
  Chicago (gaya Jurnal Konstitusi), serta aturan "dkk." dan "et al.".
- `references/target-angka.md`: angka lengkap korpus per jurnal, untuk menjelaskan hasil skrip.
- `references/contoh-artikel/`: tiga artikel contoh yang lulus pemeriksa, satu per pola (informatika
  gaya JTIIK, manajemen berhipotesis gaya JIM, hukum normatif gaya Jurnal Konstitusi). Baca contoh yang
  polanya sama sebelum menulis untuk melihat bentuk jadinya. Angka di dalamnya adalah data uji; jangan
  disalin ke artikel lain.
- `scripts/cek_gaya.py`: pemeriksa otomatis struktur dan bahasa (tanpa dependensi wajib; `python-docx`
  dipakai bila ada untuk berkas .docx).
