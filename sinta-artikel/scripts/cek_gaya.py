#!/usr/bin/env python3
"""Pemeriksa gaya artikel ilmiah berbahasa Indonesia terhadap pola jurnal SINTA 1 dan 2.

Pemakaian:
    python3 cek_gaya.py artikel.md            # laporan lengkap
    python3 cek_gaya.py artikel.docx --json   # keluaran JSON
    python3 cek_gaya.py artikel.txt --jenis hukum

Masukan: .md, .txt, atau .docx. Judul bagian dikenali dari baris markdown (#, ##)
atau baris pendek berhuruf kapital seperti "PENDAHULUAN" dan "A. PENDAHULUAN".

Rentang target berasal dari pengukuran 24 artikel SINTA 1-2 (2024-2026): sebagian besar
memakai rentang persentil ke-10 sampai ke-90 korpus. Lihat references/target-angka.md.

Hasil: setiap butir diberi status LULUS, PERINGATAN, atau GAGAL. Kode keluar 0 bila tidak
ada GAGAL, 1 bila ada.
"""
import argparse
import json
import re
import sys
import zipfile
from pathlib import Path
from statistics import mean

# --------------------------------------------------------------------------- baca berkas

def read_text(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        try:
            import docx  # type: ignore

            d = docx.Document(str(path))
            out = []
            for p in d.paragraphs:
                style = (p.style.name or "").lower() if p.style is not None else ""
                t = p.text.strip()
                if style.startswith("heading") and t:
                    out.append("## " + t)
                else:
                    out.append(t)
            return "\n\n".join(out)
        except Exception:
            with zipfile.ZipFile(path) as z:
                xml = z.read("word/document.xml").decode("utf8", "ignore")
            xml = re.sub(r"</w:p>", "\n\n", xml)
            return re.sub(r"<[^>]+>", "", xml)
    return path.read_text(encoding="utf8", errors="ignore")


# --------------------------------------------------------------------------- bagian artikel

SECTION_KEYS = {
    "abstrak": r"abstrak",
    "abstract": r"abstract",
    "kata_kunci": r"kata kunci|keywords",
    "pendahuluan": r"pendahuluan|latar belakang",
    "rumusan": r"perumusan masalah|rumusan masalah",
    "kajian": r"kajian pustaka|tinjauan pustaka|landasan teori|kerangka teori|pengembangan hipotesis",
    "metode": r"metode|metodologi|bahan dan metode",
    "hasil": r"hasil",
    "pembahasan": r"pembahasan|diskusi",
    "kesimpulan": r"kesimpulan|simpulan|penutup",
    "pustaka": r"daftar pustaka|referensi|daftar referensi|daftar rujukan|references",
    "lain": r"ucapan terima kasih|acknowledg|konflik kepentingan|kontribusi penulis|pendanaan|pernyataan",
}

EXACT_NAMES = (
    r"(abstrak|abstract|pendahuluan|latar belakang|perumusan masalah|rumusan masalah|kajian pustaka"
    r"(?: dan pengembangan hipotesis)?|tinjauan pustaka|landasan teori|metode|metode penelitian|metodologi"
    r"(?: penelitian)?|bahan dan metode|hasil|hasil penelitian|hasil dan pembahasan|hasil dan diskusi|pembahasan"
    r"|kesimpulan|simpulan|kesimpulan dan saran|penutup|daftar pustaka|referensi|daftar referensi|ucapan terima kasih"
    r"|acknowledgement|acknowledgment|pernyataan konflik kepentingan|konflik kepentingan(?: dan sumber pendanaan)?"
    r"|kontribusi penulis)"
)

HEAD_RE = re.compile(
    r"^\s{0,3}(?:#{1,4}\s*)?(?:\*\*)?\s*(?:[A-H]\.|[IVX]{1,4}\.|\d{1,2}\.?)?\s*([A-Za-z][A-Za-z &/,\-]{2,90}?)\s*(?:\*\*)?\s*:?\s*$"
)


def is_heading(line: str):
    raw = line.strip()
    if not raw or len(raw) > 100:
        return None
    md = raw.startswith("#")
    m = HEAD_RE.match(raw)
    if not m:
        return None
    name = m.group(1).strip()
    letters = [c for c in name if c.isalpha()]
    caps = letters and sum(c.isupper() for c in letters) / len(letters) > 0.8
    bold = raw.startswith("**") and raw.rstrip(":").endswith("**")
    low = name.lower()
    # Baris yang isinya persis nama bagian baku ("Pendahuluan", "3. Metode Penelitian") juga dianggap judul.
    exact = bool(re.fullmatch(EXACT_NAMES, low)) and name[:1].isupper()
    if not exact and name[:1].isupper() and len(name.split()) <= 12:
        small = {"dan", "untuk", "serta", "atau", "dalam", "terhadap", "pada", "yang", "di", "ke", "dari"}
        tws = [w.strip(",") for w in name.split()]
        title = all(w[:1].isupper() or w.lower() in small for w in tws if w)
        exact = title and bool(re.match(EXACT_NAMES, low))
    if not (md or caps or bold or exact):
        return None
    for key, pat in SECTION_KEYS.items():
        if re.search(rf"^(?:{pat})\b", low) or (key in ("hasil", "pembahasan") and re.search(pat, low)):
            return key, name
    return ("sub", name) if md else None


def split_sections(text: str):
    lines = text.splitlines()
    marks = []
    in_refs = False
    for i, ln in enumerate(lines):
        h = is_heading(ln)
        if h and h[0] != "sub":
            # Di dalam daftar pustaka, kata seperti "metode" pada judul rujukan bukan judul bagian.
            if in_refs and h[0] not in ("lain",):
                continue
            marks.append((i, h[0], h[1]))
            if h[0] == "pustaka":
                in_refs = True
    # "Kata kunci: a, b" ditulis dalam satu baris
    kk = re.search(r"^\s*\**\s*(?:kata kunci|keywords)\s*\**\s*:\s*(.+)$", text, re.I | re.M)
    sections = {}
    for n, (i, key, name) in enumerate(marks):
        end = marks[n + 1][0] if n + 1 < len(marks) else len(lines)
        body = "\n".join(lines[i + 1 : end]).strip()
        if key in ("hasil",) and re.search(r"pembahasan|diskusi", name, re.I):
            key = "hasil_pembahasan"
        if key in sections:
            sections[key] += "\n\n" + body
        else:
            sections[key] = body
    return sections, marks, (kk.group(1) if kk else None)


def body_text(text: str, marks):
    """Badan artikel: dari Pendahuluan sampai sebelum Daftar Pustaka atau bagian penutup administratif."""
    lines = text.splitlines()
    start = next((i for i, k, _ in marks if k == "pendahuluan"), None)
    if start is None:
        return text
    stop = next((i for i, k, _ in marks if i > start and k in ("pustaka", "lain")), len(lines))
    return "\n".join(lines[start:stop])


# --------------------------------------------------------------------------- pengukuran bahasa

def strip_markup(text: str) -> str:
    t = re.sub(r"^\s{0,3}#{1,6}\s.*$", "", text, flags=re.M)  # judul markdown
    t = re.sub(r"^\s*\|.*\|\s*$", "", t, flags=re.M)  # baris tabel markdown
    t = re.sub(r"^\s*(?:Tabel|Gambar|Table|Figure)\s+\d+\.?.*$", "", t, flags=re.M)  # keterangan tabel/gambar
    t = re.sub(r"\*\*|__|\*|_|`", "", t)
    t = re.sub(r"\[\^?\d+\]", "", t)
    t = re.sub(r"\[(.*?)\]\((.*?)\)", r"\1", t)
    return t


def paragraphs(text: str):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def words(text: str):
    return re.findall(r"[A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ]+)*", text)


ABBR = r"(?:dkk|et al|al|dll|dsb|No|Vol|hlm|Hal|ayat|Tbk|PT|CV|Dr|Prof|cm|mg|kg|mL|ml|vs|i\.e|e\.g|sd|Ir|H|M|S)"


def sentences(text: str):
    flat = []
    for p in paragraphs(text):
        if re.match(r"^\s*([-•*]|\d+[.)])\s", p):
            continue
        flat.append(re.sub(r"\s+", " ", p))
    t = " ".join(flat)
    t = re.sub(rf"\b({ABBR})\.", r"\1<D>", t)
    t = re.sub(r"(\d)\.(\d)", r"\1<D>\2", t)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(])", t)
    out = []
    for p in parts:
        p = p.replace("<D>", ".").strip()
        if 3 <= len(words(p)) <= 160:
            out.append(p)
    return out


def per_k(n, total):
    return round(1000 * n / total, 2) if total else 0.0


DI_SKIP = set(
    "di dia diri dirinya dinding dinas dinamika dinamis digital diet diagram diagnosis diameter diskusi dimensi "
    "direktur direksi disiplin distribusi dimana dini dingin diam dinasti diploma diplomasi divisi dialog dialektika "
    "diskriminasi disertasi diversifikasi diferensiasi digitalisasi dividen dikotomi diskon diesel dimensional dimensinya "
    "diskusinya disiplinnya distribusinya divisinya direktori diktat diksi dilema dinosaurus diorama disk display".split()
)
ME_SKIP = set("memang mereka media medis metode menit menteri meja merah mesin melalui menurut meski meskipun menu merek".split())


def is_passive(w: str) -> bool:
    lw = w.lower()
    return bool(re.match(r"^di[a-z]{4,}$", lw)) and lw not in DI_SKIP and not lw.startswith(("diag", "digit", "diskus", "dinam"))


def is_active(w: str) -> bool:
    lw = w.lower()
    return bool(re.match(r"^(?:me|mem|men|meng|meny)[a-z]{3,}$", lw)) and lw not in ME_SKIP


AI_PHRASES = {
    "di era / dalam era": r"\b(di|dalam) era\b",
    "lanskap": r"\blanskap\b",
    "krusial": r"\bkrusial\b",
    "esensial": r"\besensial\b",
    "memainkan peran": r"\bmemainkan peran\b",
    "holistik": r"\bholistik\b",
    "komprehensif": r"\bkomprehensif\b",
    "menyoroti": r"\bmenyoroti\b",
    "menggarisbawahi": r"\bmenggarisbawahi\b",
    "wawasan berharga": r"\bwawasan (yang )?berharga\b",
    "secara keseluruhan": r"\bsecara keseluruhan\b",
    "pada akhirnya": r"\bpada akhirnya\b",
    "tidak hanya ... tetapi juga": r"\btidak hanya\b[^.]{0,80}\btetapi juga\b",
    "bukan hanya ... tetapi juga": r"\bbukan hanya\b[^.]{0,80}\b(tetapi|melainkan) juga\b",
    "penting untuk dicatat": r"\b(penting untuk dicatat|perlu dicatat|patut dicatat)\b",
    "menariknya": r"\bmenariknya\b",
    "lebih dari sekadar": r"\blebih dari sekadar\b",
    "mendalam": r"\b(lebih )?mendalam\b",
    "ekosistem (kiasan)": r"\bekosistem (bisnis|digital|pendidikan|kerja)\b",
    "menavigasi": r"\bmenavigasi\b",
    "membuka jalan": r"\bmembuka jalan\b",
    "tak terpisahkan": r"\b(tak|tidak) terpisahkan\b",
    "semakin kompleks/ketat": r"\bsemakin (kompleks|ketat|kompetitif|dinamis)\b",
    "seiring berjalannya waktu": r"\bseiring (berjalannya|perkembangan) (waktu|zaman)\b",
}

NONBAKU = {
    "mempengaruhi": "memengaruhi",
    "dipengaruhi oleh oleh": "dipengaruhi oleh",
    "analisa": "analisis",
    "menganalisa": "menganalisis",
    "dianalisa": "dianalisis",
    "resiko": "risiko",
    "praktek": "praktik",
    "aktifitas": "aktivitas",
    "efektifitas": "efektivitas",
    "produktifitas": "produktivitas",
    "kreatifitas": "kreativitas",
    "obyek": "objek",
    "subyek": "subjek",
    "hipotesa": "hipotesis",
    "sistim": "sistem",
    "kwalitas": "kualitas",
    "kwantitas": "kuantitas",
    "nampak": "tampak",
    "ijin": "izin",
    "jaman": "zaman",
    "merubah": "mengubah",
    "dirubah": "diubah",
    "perubahan-perubahan": "perubahan",
    "karir": "karier",
    "tehnik": "teknik",
    "tehnologi": "teknologi",
    "konsekwensi": "konsekuensi",
    "frekwensi": "frekuensi",
    "standarisasi": "standardisasi",
    "dimana": "di mana (atau 'yang', 'tempat')",
    "diantara": "di antara",
    "disamping": "di samping",
    "kedepan": "ke depan",
    "dibawah": "di bawah",
    "diatas": "di atas",
    "sekedar": "sekadar",
    "apapun": "apa pun",
    "manapun": "mana pun",
    "bagaimanapun juga": "bagaimanapun",
}

CIT_RE = re.compile(
    r"\((?:[^()]{0,160}?(?:19|20)\d\d[a-z]?)\)"  # (Penulis, 2021) / (A, 2020; B, 2021)
    r"|\b[A-Z][A-Za-z\-']+(?: et al\.| dkk\.?| (?:&|dan) [A-Z][A-Za-z\-']+)? \((?:19|20)\d\d[a-z]?\)"  # Penulis (2021)
    r"|\[\d+(?:\s*[,–-]\s*\d+)*\]"  # [1] / [2, 3]
    r"|\[\^\d+\]"  # catatan kaki markdown
    r"|[¹²³⁴⁵⁶⁷⁸⁹⁰]+"  # superskrip
    r"|<sup>\d+(?:[,–-]\d+)*</sup>"
)

PLACEHOLDER_RE = re.compile(r"\[perlu rujukan\]|\[rujukan\]|\(Nama,? (?:dkk\.,? )?\d{4}\)|\bNama (?:dkk\. )?\(\d{4}\)|\bXXXX\b|\?\?\?", re.I)


# --------------------------------------------------------------------------- pemeriksaan

def check(text: str, jenis: str = "umum"):
    # Definisi catatan kaki Markdown ("[^1]: ...") adalah catatan, bukan isi bagian tempat ia diletakkan.
    footnotes = re.findall(r"(?m)^\[\^\d+\]:.*$", text)
    text = re.sub(r"(?m)^\[\^\d+\]:.*$", "", text)
    sections, marks, kk_line = split_sections(text)
    body_raw = body_text(text, marks)
    body = strip_markup(body_raw)
    ws = words(body)
    n = len(ws)
    low = body.lower()
    sents = sentences(body)
    slen = [len(words(s)) for s in sents]
    res = []

    def add(kode, label, status, nilai, target, saran=""):
        res.append({"kode": kode, "butir": label, "status": status, "nilai": nilai, "target": target, "saran": saran})

    def band(kode, label, val, lo, hi, saran, hard=False, lo_hard=None, hi_hard=None):
        if lo <= val <= hi:
            st = "LULUS"
        else:
            st = "PERINGATAN"
            if hard:
                if (lo_hard is not None and val < lo_hard) or (hi_hard is not None and val > hi_hard):
                    st = "GAGAL"
        add(kode, label, st, val, f"{lo}–{hi}", "" if st == "LULUS" else saran)

    # --- struktur
    have = set(sections)
    need = ["pendahuluan", "metode", "kesimpulan", "pustaka"]
    if jenis == "hukum":
        need = ["pendahuluan", "kesimpulan", "pustaka"]
    has_result = bool(have & {"hasil", "hasil_pembahasan", "pembahasan"})
    missing = [k for k in need if k not in have] + ([] if has_result else ["hasil/pembahasan"])
    add("S1", "Bagian wajib lengkap", "LULUS" if not missing else "GAGAL", ", ".join(sorted(have)) or "-",
        "Pendahuluan, Metode, Hasil dan/atau Pembahasan, Kesimpulan, Daftar Pustaka",
        "" if not missing else "Tambahkan bagian: " + ", ".join(missing))

    order_keys = [k for _, k, _ in marks if k in ("pendahuluan", "metode", "hasil", "pembahasan", "kesimpulan", "pustaka")]
    want = ["pendahuluan", "metode", "hasil", "pembahasan", "kesimpulan", "pustaka"]
    pos = [want.index(k) for k in order_keys]
    add("S2", "Urutan bagian", "LULUS" if pos == sorted(pos) else "PERINGATAN", " → ".join(order_keys), "urut IMRaD",
        "" if pos == sorted(pos) else "Susun ulang: Pendahuluan, Metode, Hasil, Pembahasan, Kesimpulan, Daftar Pustaka.")

    # --- abstrak
    ab = sections.get("abstrak")
    if ab is None:
        alt = "PERINGATAN" if sections.get("abstract") else "GAGAL"
        add("A1", "Abstrak berbahasa Indonesia ada", alt, "tidak ada", "ada",
            "Tambahkan ABSTRAK berbahasa Indonesia (kecuali jurnal tujuan memang hanya meminta abstract bahasa Inggris).")
    else:
        ab_clean = re.split(r"(?im)^\s*\**\s*(kata kunci|keywords)\b", ab)[0]
        abw = len(strip_markup(ab_clean).split())
        band("A1", "Panjang abstrak (kata)", abw, 150, 250, "Abstrak korpus 144–245 kata. Ringkas atau tambah hasil berangka.", True, 100, 320)
        ab_par = len(paragraphs(ab_clean))
        labeled = bool(re.search(r"(?i)\b(latar belakang|tujuan|metode|hasil|kesimpulan)\s*:", ab_clean))
        add("A2", "Abstrak satu paragraf (atau berlabel ala Amerta)", "LULUS" if ab_par == 1 or labeled else "PERINGATAN", ab_par, "1 paragraf",
            "" if ab_par == 1 or labeled else "Gabungkan abstrak menjadi satu paragraf.")
        has_num = bool(re.search(r"\d", ab_clean))
        add("A3", "Abstrak memuat angka hasil", "LULUS" if has_num else "PERINGATAN", has_num, "ada angka",
            "" if has_num else "Laporkan hasil utama dengan angka (persentase, koefisien, p-value, nilai terbaik).")
        aim = bool(re.search(r"(?i)\b(bertujuan|tujuan penelitian ini|tujuan artikel ini|(penelitian|artikel|kajian|studi|tulisan) ini (menganalisis|mengkaji|membahas|menelaah|mengevaluasi|membandingkan|mengembangkan))\b", ab_clean))
        add("A4", "Abstrak menyebut tujuan", "LULUS" if aim else "PERINGATAN", aim, "ada",
            "" if aim else "Buka abstrak dengan 'Penelitian ini bertujuan ...'.")
        praise = re.findall(r"(?i)wawasan (?:yang )?berharga|kontribusi (?:yang )?(?:besar|signifikan|berharga)|sangat penting bagi", ab_clean)
        add("A5", "Abstrak tanpa memuji temuan sendiri", "LULUS" if not praise else "PERINGATAN", len(praise), "0",
            "" if not praise else "Hapus klaim nilai; ganti dengan makna temuan yang konkret.")

    kws = kk_line or sections.get("kata_kunci")
    if kws:
        k = [x for x in re.split(r"[;,]", kws.splitlines()[0]) if x.strip()]
        band("A6", "Jumlah kata kunci", len(k), 3, 6, "Pakai 3–6 kata kunci, dipisah titik koma atau koma.")
    else:
        add("A6", "Jumlah kata kunci", "PERINGATAN", 0, "3–6", "Tambahkan baris 'Kata kunci: ...'.")

    # --- pendahuluan
    intro = strip_markup(sections.get("pendahuluan", ""))
    iw = len(intro.split())
    if iw:
        band("P1", "Panjang Pendahuluan (kata)", iw, 400, 1500, "Korpus 380–1.800 kata; median sekitar 850.")
        cites = len(CIT_RE.findall(sections.get("pendahuluan", "")))
        dens = per_k(cites, iw)
        add("P2", "Kepadatan sitasi Pendahuluan (per 1.000 kata)", "LULUS" if dens >= 10 else ("PERINGATAN" if dens >= 4 else "GAGAL"),
            dens, "≥ 10 (korpus APA/Harvard 12–44)",
            "" if dens >= 10 else "Hampir setiap klaim fakta di Pendahuluan perlu rujukan di akhir kalimat.")
        last = " ".join(paragraphs(intro)[-2:]).lower() if paragraphs(intro) else ""
        aim = bool(re.search(r"\b(bertujuan|tujuan (penelitian|artikel|kajian) ini)\b", last)) or bool(sections.get("rumusan"))
        add("P3", "Tujuan dinyatakan di akhir Pendahuluan", "LULUS" if aim else "PERINGATAN", aim, "ada",
            "" if aim else "Tutup Pendahuluan dengan satu kalimat 'Penelitian ini bertujuan ...'.")
        novelty = bool(re.search(r"\b(kebaruan|novelty|orisinalitas|celah penelitian|belum (banyak )?(dikaji|diteliti))\b", intro.lower()))
        add("P4", "Pernyataan kebaruan atau celah penelitian", "LULUS" if novelty else "PERINGATAN", novelty, "ada",
            "" if novelty else "Tambahkan 'Kebaruan penelitian ini terletak pada ...' sebelum kalimat tujuan.")
        first = paragraphs(intro)[0] if paragraphs(intro) else ""
        generic = re.search(r"(?i)^(di|dalam) (era|tengah|zaman)\b|^seiring (dengan )?perkembangan|^dewasa ini|^pada era", first.strip())
        add("P5", "Pendahuluan dibuka dengan kondisi nyata, bukan kalimat umum soal zaman", "LULUS" if not generic else "PERINGATAN",
            first[:70] + ("…" if len(first) > 70 else ""), "fakta + angka + sumber",
            "" if not generic else "Ganti pembuka dengan data atau kondisi nyata yang bersumber.")

    # --- metode
    met = strip_markup(sections.get("metode", ""))
    if met:
        mw = words(met)
        mp = sum(is_passive(w) for w in mw)
        ma = sum(is_active(w) for w in mw)
        ratio = round(mp / ma, 2) if ma else float(mp)
        band("M1", "Rasio pasif di-/aktif me- di Metode", ratio, 0.4, 5.0, "Metode korpus banyak memakai pasif: 'Data dikumpulkan ...', 'Sampel dipilih ...'.")
        items = {
            "pendekatan/desain": r"pendekatan|desain|jenis penelitian|eksperimen|normatif|kualitatif|kuantitatif|r&d|rancangan",
            "populasi/sampel/bahan": r"populasi|sampel|responden|informan|bahan|dataset|data sekunder|objek penelitian",
            "pengumpulan data": r"dikumpulkan|pengumpulan data|kuesioner|wawancara|observasi|dokumentasi|diperoleh dari|diunduh|diukur|studi kepustakaan|penelusuran bahan|bahan hukum (dikumpulkan|diperoleh|ditelusuri)",
            "analisis data": r"dianalisis|analisis data|uji |regresi|sem|pls|anova|statistik|perangkat lunak|software|python|spss|evaluasi model",
        }
        miss = [k for k, p in items.items() if not re.search(p, met.lower())]
        add("M2", "Metode memuat pendekatan, sampel/bahan, pengumpulan, analisis", "LULUS" if not miss else "PERINGATAN",
            "kurang: " + ", ".join(miss) if miss else "lengkap", "lengkap",
            "" if not miss else "Lengkapi Metode dengan: " + ", ".join(miss))

    # --- hasil dan pembahasan
    hp = strip_markup(" ".join(sections.get(k, "") for k in ("hasil", "hasil_pembahasan", "pembahasan")))
    if hp.strip():
        refs = len(re.findall(r"\b(Tabel|Gambar)\s+\d", hp))
        add("H1", "Hasil merujuk Tabel/Gambar", "LULUS" if refs or jenis == "hukum" else "PERINGATAN", refs, "≥ 1 (kecuali hukum)",
            "" if refs or jenis == "hukum" else "Rujuk tabel/gambar sebelum menafsirkan: 'Berdasarkan Tabel 2, ...'.")
        cmp_ = len(re.findall(r"(?i)\b(sejalan dengan|sesuai dengan|selaras dengan|didukung oleh|berbeda dengan|bertentangan dengan|konsisten dengan)\b", hp))
        add("H2", "Pembahasan membandingkan dengan penelitian lain", "LULUS" if cmp_ >= 2 else "PERINGATAN", cmp_, "≥ 2",
            "" if cmp_ >= 2 else "Bandingkan temuan dengan penelitian terdahulu: 'Temuan ini sejalan dengan X (2023) ...'.")
        hcites = len(CIT_RE.findall(" ".join(sections.get(k, "") for k in ("hasil", "hasil_pembahasan", "pembahasan"))))
        add("H3", "Ada rujukan di Hasil dan Pembahasan", "LULUS" if hcites >= 2 else "PERINGATAN", hcites, "≥ 2",
            "" if hcites >= 2 else "Pembahasan perlu mengutip penelitian lain dan teori.")

    # --- kesimpulan
    kes = sections.get("kesimpulan", "")
    if kes:
        bullets = len(re.findall(r"(?m)^\s*([-•*]|\d+[.)])\s+\S", kes))
        add("K1", "Kesimpulan berupa prosa", "LULUS" if bullets == 0 else "GAGAL", bullets, "0 baris poin",
            "" if bullets == 0 else "Tulis ulang kesimpulan sebagai 1–2 paragraf prosa.")
        kw_ = len(strip_markup(kes).split())
        band("K2", "Panjang Kesimpulan (kata)", kw_, 60, 400, "Kesimpulan korpus 1–2 paragraf, mengulang temuan utama tanpa info baru.")
        kc = len(CIT_RE.findall(kes))
        add("K3", "Kesimpulan tanpa sitasi baru", "LULUS" if kc == 0 else "PERINGATAN", kc, "0",
            "" if kc == 0 else "Kesimpulan tidak memuat rujukan baru.")

    # --- daftar pustaka
    dp = sections.get("pustaka", "")
    if dp:
        # Entri dihitung dua cara: per paragraf/butir daftar, dan per awal entri ("Nama, A." / "1." / "[1]" / "NAMA,").
        by_para = [p for p in paragraphs(dp) if re.search(r"(19|20)\d\d", p) and len(p.split()) <= 90]
        start_re = re.compile(r"^\s*(?:[-*]\s+)?(?:\[\d+\]\s*|\d+\.\s*)?(?:[A-Z][A-Za-z'’\-]+(?: [A-Z][A-Za-z'’\-]+)?,\s+[A-Z]|[A-Z]{3,}[ ,]|[A-Z][a-z]+ [A-Z][a-z]+\.)")
        lines_ = dp.splitlines()
        starts, cur = [], []
        for ln in lines_:
            if start_re.match(ln) and cur:
                starts.append(" ".join(cur))
                cur = []
            if ln.strip():
                cur.append(ln.strip())
        if cur:
            starts.append(" ".join(cur))
        by_start = [e for e in starts if re.search(r"(19|20)\d\d", e)]
        entries = by_para if len(by_para) >= len(by_start) else by_start
        ne = len(entries)
        band("D1", "Jumlah entri daftar pustaka", ne, 15, 70, "Korpus umumnya 20–65 rujukan; artikel pendek minimal 15.", True, 8, None)
        yrs = [int(y) for e in entries for y in re.findall(r"\b((?:19|20)\d\d)\b", e)[:1]]
        if yrs:
            import datetime
            cut = datetime.date.today().year - 10
            recent = round(100 * sum(y >= cut for y in yrs) / len(yrs))
            lo = 30 if jenis == "hukum" else 60
            add("D2", "Rujukan 10 tahun terakhir (%)", "LULUS" if recent >= lo else "PERINGATAN", recent, f"≥ {lo}",
                "" if recent >= lo else "Banyak rujukan lama. Sarankan pengguna menambah rujukan 10 tahun terakhir; jangan mengarang rujukan baru.")
        doi = sum(bool(re.search(r"doi\.org|\bdoi:", e, re.I)) for e in entries)
        need_doi = 0.0 if jenis == "hukum" else 0.4  # bahan hukum (peraturan, putusan, buku) umumnya tanpa DOI
        add("D3", "Entri ber-DOI atau bertautan", "LULUS" if doi >= ne * need_doi else "PERINGATAN", f"{doi}/{ne}", f"≥ {int(need_doi*100)}%",
            "" if doi >= ne * need_doi else "Tambahkan DOI atau URL untuk artikel jurnal.")

    ph = PLACEHOLDER_RE.findall(text)
    add("D4", "Penanda rujukan yang belum diisi", "LULUS" if not ph else "PERINGATAN", len(ph), "0",
        "" if not ph else "Ganti penanda '[perlu rujukan]' / 'Nama (tahun)' dengan rujukan nyata yang sudah dicek.")

    # --- bahasa (badan artikel)
    if n:
        avg = round(mean(slen), 1) if slen else 0
        band("B1", "Rata-rata kata per kalimat", avg, 19, 32, "Korpus 19–33. Gabungkan klaim, alasan, dan rujukan dalam satu kalimat; pecah yang terlalu panjang.", True, 15, 40)
        short = round(100 * sum(l < 12 for l in slen) / len(slen), 1) if slen else 0
        band("B2", "Kalimat < 12 kata (%)", short, 0, 25, "Korpus 6–25%. Sambung kalimat pendek dengan 'sehingga', 'yang', 'karena', 'serta'.", True, None, 35)
        lng = round(100 * sum(l > 30 for l in slen) / len(slen), 1) if slen else 0
        band("B3", "Kalimat > 30 kata (%)", lng, 8, 42, "Korpus 8–41%.")
        di = sum(is_passive(w) for w in ws)
        me = sum(is_active(w) for w in ws)
        r = round(di / me, 2) if me else 0
        band("B4", "Rasio pasif di-/aktif me- (seluruh badan)", r, 0.28, 1.2, "Korpus 0,28–0,88 (lab sampai 1,8). Pakai pasif untuk prosedur dan hasil.")
        unquoted = re.sub(r"\"[^\"]{0,200}\"|“[^”]{0,200}”|'[^']{0,200}'", " ", low)  # kutipan butir kuesioner/wawancara tidak dihitung
        pron = len(re.findall(r"\b(kami|saya|kita|aku)\b", unquoted))
        add("B5", "Kata ganti orang pertama (kami/saya/kita)", "LULUS" if pron == 0 else ("PERINGATAN" if per_k(pron, n) <= 1.0 else "GAGAL"),
            pron, "0", "" if pron == 0 else "Ganti dengan 'penelitian ini', 'peneliti', atau kalimat pasif.")
        pi = per_k(len(re.findall(r"\b(penelitian|studi|kajian|artikel) ini\b", low)), n)
        band("B6", "'penelitian ini' per 1.000 kata", pi, 0.4, 5.5, "Korpus 0,4–5,7. Variasikan dengan pasif atau subjek konkret.")
        seh = per_k(len(re.findall(r"\bsehingga\b", low)), n)
        band("B7", "'sehingga' per 1.000 kata", seh, 0.5, 5.0, "Korpus 0,6–6,1, median 2,2. Jangan berlebihan.")
        ai_hits = {k: len(re.findall(p, low)) for k, p in AI_PHRASES.items()}
        ai_hits = {k: v for k, v in ai_hits.items() if v}
        ai_rate = per_k(sum(ai_hits.values()), n)
        st = "LULUS" if ai_rate <= 3.0 else ("PERINGATAN" if ai_rate <= 5.0 else "GAGAL")
        add("B8", "Frasa khas AI per 1.000 kata", st, ai_rate, "≤ 3 (korpus: median 1,7, maksimum 3,2)",
            "" if st == "LULUS" else "Ganti: " + ", ".join(f"{k} ({v}x)" for k, v in ai_hits.items()))
        em = body_raw.count("—") + len(re.findall(r"\s--\s", body_raw))
        add("B9", "Tanda pisah panjang (—)", "LULUS" if per_k(em, n) <= 0.5 else "GAGAL", em, "≤ 0,5 per 1.000 kata (korpus median 0)",
            "" if per_k(em, n) <= 0.5 else "Ganti tanda pisah dengan koma, kurung, atau kalimat baru.")
        excl = body.count("!")
        add("B10", "Tanda seru", "LULUS" if excl == 0 else "PERINGATAN", excl, "0", "" if excl == 0 else "Hapus tanda seru.")
        bul = len(re.findall(r"(?m)^\s*[-•*]\s+\S", body_raw))
        nums = len(re.findall(r"(?m)^\s*\d+[.)]\s+[a-z]", body_raw))
        lim = 1.0 if jenis != "hukum" else 2.0
        b_rate = per_k(bul + nums, n)
        add("B11", "Baris berpoin di badan artikel (per 1.000 kata)", "LULUS" if b_rate <= lim else ("PERINGATAN" if b_rate <= 4 else "GAGAL"),
            bul + nums, f"≤ {lim} per 1.000 kata (korpus 0,07)",
            "" if b_rate <= lim else "Ubah daftar menjadi paragraf. Daftar hanya untuk rumusan masalah atau langkah prosedur.")
        colon = per_k(body.count(":"), n)
        band("B12", "Titik dua per 1.000 kata", colon, 0, 17, "Korpus median 3,7. Hindari titik dua untuk membuka daftar dalam prosa.")
        conn = len(re.findall(r"\b(hal ini|hal tersebut|selain itu|oleh karena itu|dengan demikian|tersebut|sementara itu|di sisi lain)\b", low))
        band("B13", "Penghubung rujukan khas korpus per 1.000 kata", per_k(conn, n), 3, 20, "Pakai 'hal ini', 'tersebut', 'selain itu', 'oleh karena itu' untuk menyambung antarkalimat.")
        bad_start = [s[:60] for s in sents if re.match(r"(?i)^(sehingga|dan|tetapi|yang)\b", s)
                     or (re.match(r"(?i)^karena\b", s) and "," not in s)]
        add("B14", "Kalimat diawali 'Sehingga/Dan/Tetapi/Karena/Yang'", "LULUS" if not bad_start else "PERINGATAN", len(bad_start), "0",
            "" if not bad_start else "Kalimat tidak utuh: " + " | ".join(bad_start[:3]))
        found = []
        antar = len(re.findall(r"\bantar (?!jemput|kota|pulau)[a-z]{3,}", low))
        if antar:
            found.append(f"antar X → antarX, ditulis serangkai ({antar}x)")
        for wrong, right in NONBAKU.items():
            c = len(re.findall(rf"\b{re.escape(wrong)}", low)) if wrong.endswith(" ") else len(re.findall(rf"\b{re.escape(wrong)}\b", low))
            if c:
                found.append(f"{wrong.strip()} → {right} ({c}x)")
        add("B15", "Ejaan baku (KBBI/EYD)", "LULUS" if not found else "PERINGATAN", len(found), "0",
            "" if not found else "; ".join(found))
        rhetorical = len(re.findall(r"\?", body))
        add("B16", "Pertanyaan retoris di badan artikel", "LULUS" if rhetorical <= (4 if jenis == "hukum" else 1) else "PERINGATAN", rhetorical,
            "≤ 1 (hukum: hanya rumusan masalah)", "" if rhetorical <= (4 if jenis == "hukum" else 1) else "Ubah pertanyaan menjadi pernyataan.")

    summary = {
        "kata_badan": n,
        "kalimat": len(sents),
        "lulus": sum(r["status"] == "LULUS" for r in res),
        "peringatan": sum(r["status"] == "PERINGATAN" for r in res),
        "gagal": sum(r["status"] == "GAGAL" for r in res),
    }
    summary["putusan"] = "LULUS" if summary["gagal"] == 0 and summary["peringatan"] <= 3 else ("PERLU PERBAIKAN" if summary["gagal"] == 0 else "GAGAL")
    return summary, res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--jenis", choices=["umum", "hukum"], default="umum",
                    help="'hukum' untuk artikel hukum normatif (catatan kaki, tanpa tabel, rumusan masalah).")
    a = ap.parse_args()
    text = read_text(Path(a.file))
    summary, res = check(text, a.jenis)
    if a.json:
        print(json.dumps({"ringkasan": summary, "butir": res}, ensure_ascii=False, indent=1))
    else:
        icon = {"LULUS": "✓", "PERINGATAN": "!", "GAGAL": "✗"}
        print(f"Putusan: {summary['putusan']}  (lulus {summary['lulus']}, peringatan {summary['peringatan']}, gagal {summary['gagal']}; "
              f"{summary['kata_badan']} kata, {summary['kalimat']} kalimat di badan artikel)\n")
        for r in res:
            line = f" {icon[r['status']]} [{r['kode']}] {r['butir']}: {r['nilai']} (target {r['target']})"
            print(line)
            if r["saran"]:
                print(f"     → {r['saran']}")
    sys.exit(1 if summary["gagal"] else 0)


if __name__ == "__main__":
    main()
