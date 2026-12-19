"""Ukuran gaya bahasa untuk teks artikel ilmiah berbahasa Indonesia.

Dipakai dua cara:
  python3 metrics.py corpus <folder_txt>   -> ringkasan per artikel + rata-rata korpus (JSON)
  python3 metrics.py file <file.txt> ...   -> ukuran untuk teks lepas (mis. contoh tulisan Claude)
"""
import json
import re
import sys
from pathlib import Path
from statistics import mean, median

from wordfreq import zipf_frequency

START = re.compile(r"^\s*(?:[A-E]\.\s*)?(PENDAHULUAN|Pendahuluan)\b", re.M)
END = re.compile(
    r"^\s*(DAFTAR PUSTAKA|Daftar Pustaka|REFERENSI|DAFTAR REFERENSI|ACKNOWLEDGEMENT|UCAPAN TERIMA KASIH|"
    r"Pernyataan Konflik Kepentingan|KONFLIK KEPENTINGAN)\b",
    re.M,
)


def body_of(text: str) -> str:
    m = START.search(text)
    s = m.start() if m else 0
    e_all = [x.start() for x in END.finditer(text) if x.start() > s]
    e = min(e_all) if e_all else len(text)
    return text[s:e]


def clean(text: str) -> str:
    # Gabungkan pemenggalan kata di akhir baris, rapikan spasi.
    text = re.sub(r"-\n(\w)", r"\1", text)
    lines = []
    for ln in text.splitlines():
        t = ln.strip()
        # buang baris yang hampir pasti bukan kalimat (angka tabel, header halaman, nomor halaman)
        if not t:
            lines.append("")
            continue
        letters = sum(c.isalpha() for c in t)
        if letters < 0.5 * len(t):
            continue
        if re.search(r"(ISSN|Volume \d|Vol\. \d|hlm\.|Laman Jurnal|Available online|doi\.org|Journal Homepage)", t):
            continue
        lines.append(t)
    text = "\n".join(lines)
    text = re.sub(r"\n(?!\n)", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    return text


ABBR = r"(?:dkk|et al|al|dll|dsb|No|Vol|hlm|Hal|Pasal|ayat|UU|Tbk|PT|Dr|Prof|S\.H|M\.H|cm|mg|g|mL|ml|kg|vs|Fig|Tab|i\.e|e\.g|yth|cf|sd|SD)"


def sentences(text: str):
    t = re.sub(rf"\b({ABBR})\.", r"\1<DOT>", text)
    t = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", t)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(])", t)
    out = []
    for p in parts:
        p = p.replace("<DOT>", ".").strip()
        w = words(p)
        if 4 <= len(w) <= 150:
            out.append(p)
    return out


def words(text: str):
    return re.findall(r"[A-Za-zÀ-ÿ]+(?:-[A-Za-zÀ-ÿ]+)*", text)


def per_k(count, n):
    return round(1000 * count / n, 2) if n else 0.0


PATTERNS = {
    # kata ganti dan penunjuk diri
    "saya": r"\bsaya\b",
    "kami": r"\bkami\b",
    "kita": r"\bkita\b",
    "penulis": r"\bpenulis\b",
    "peneliti": r"\bpeneliti\b",
    "penelitian_ini": r"\b(penelitian|studi|kajian|artikel|tulisan) ini\b",
    # kata rujukan khas tulisan ilmiah Indonesia
    "tersebut": r"\btersebut\b",
    "hal_ini": r"\bhal (ini|tersebut)\b",
    "yaitu_yakni": r"\b(yaitu|yakni)\b",
    "adapun": r"\badapun\b",
    "dimana": r"\b(dimana|di mana)\b",
    "merupakan": r"\bmerupakan\b",
    "adalah": r"\badalah\b",
    "terhadap": r"\bterhadap\b",
    "berdasarkan": r"\bberdasarkan\b",
    # penghubung antarkalimat
    "selain_itu": r"\bselain itu\b",
    "namun": r"\bnamun\b",
    "akan_tetapi": r"\b(akan tetapi|tetapi)\b",
    "oleh_karena_itu": r"\b(oleh karena itu|oleh sebab itu|karena itu)\b",
    "sehingga": r"\bsehingga\b",
    "dengan_demikian": r"\bdengan demikian\b",
    "hal_ini_menunjukkan": r"\bhal ini (menunjukkan|mengindikasikan|disebabkan|sejalan|sesuai)\b",
    "sejalan_sesuai": r"\b(sejalan dengan|sesuai dengan|selaras dengan|didukung oleh)\b",
    # penanda hasil
    "menunjukkan": r"\bmenunjukkan\b",
    "signifikan": r"\bsignifikan\b",
    "diketahui": r"\bdiketahui\b",
    "dilakukan": r"\bdilakukan\b",
    "digunakan": r"\bdigunakan\b",
    # pagar (hedging)
    "diduga_kemungkinan": r"\b(diduga|kemungkinan|dimungkinkan|cenderung|relatif)\b",
    # pola yang sering muncul pada tulisan AI berbahasa Indonesia
    "ai_tidak_hanya": r"\btidak hanya\b.{0,80}\btetapi juga\b",
    "ai_krusial_esensial": r"\b(krusial|esensial|vital|fundamental)\b",
    "ai_lanskap_ekosistem": r"\b(lanskap|ekosistem|ranah)\b",
    "ai_memainkan_peran": r"\bmemainkan peran\b",
    "ai_komprehensif_holistik": r"\b(komprehensif|holistik|menyeluruh)\b",
    "ai_menyoroti": r"\b(menyoroti|menggarisbawahi|menegaskan)\b",
    "ai_era": r"\b(di era|dalam era|era digital|era modern)\b",
    "ai_secara_keseluruhan": r"\b(secara keseluruhan|pada akhirnya|pada intinya)\b",
    "ai_penting_untuk": r"\b(penting untuk|perlu dicatat|patut dicatat)\b",
    "ai_mendalam": r"\b(mendalam|lebih dalam)\b",
    "ai_memastikan": r"\bmemastikan\b",
}

MARKS = {
    "em_dash": "—",
    "en_dash_spasi": " – ",
    "titik_koma": ";",
    "titik_dua": ":",
    "tanya": "?",
    "seru": "!",
    "kurung": "(",
}

DI_SKIP = {"di", "dia", "diri", "dirinya", "dikit", "dinding", "dinas", "dinamika", "dinamis", "digital", "diet",
           "diagram", "diagnosis", "diameter", "diskusi", "dimensi", "direktur", "direksi", "disiplin", "distribusi",
           "dimana", "dini", "dingin", "diam", "dia", "dinasti", "diploma", "diplomasi", "divisi", "dialog", "dialektika",
           "dimensional", "diskriminasi", "disertasi", "diversifikasi", "diferensiasi", "digitalisasi", "dividen",
           "dikotomi", "dimas", "dinilai_"}


def is_passive_di(w: str) -> bool:
    lw = w.lower()
    return lw.startswith("di") and len(lw) > 5 and lw not in DI_SKIP and zipf_frequency(lw, "id") > 1.0 and not lw.startswith("diag") and not lw.startswith("digit")


def is_active_me(w: str) -> bool:
    lw = w.lower()
    return bool(re.match(r"^(me|mem|men|meng|meny)[a-z]{3,}$", lw)) and lw not in {"memang", "mereka", "media", "medis", "metode", "menit", "menteri", "meja", "merah", "mesin", "melalui", "menurut", "meski", "meskipun", "menjadi", "memiliki"}


def english_terms(ws):
    out = []
    for w in ws:
        lw = w.lower()
        if len(lw) < 4 or "-" in lw:
            continue
        en = zipf_frequency(lw, "en")
        idf = zipf_frequency(lw, "id")
        if en >= 2.5 and idf < 1.5:
            out.append(lw)
    return out


def measure(text: str) -> dict:
    body = clean(text)
    sents = sentences(body)
    ws = words(body)
    n = len(ws)
    low = body.lower()
    slens = [len(words(s)) for s in sents]
    res = {
        "kata": n,
        "kalimat": len(sents),
        "rata2_kata_per_kalimat": round(mean(slens), 1) if slens else 0,
        "median_kata_per_kalimat": median(slens) if slens else 0,
        "pct_kalimat_>30_kata": round(100 * sum(l > 30 for l in slens) / len(slens), 1) if slens else 0,
        "pct_kalimat_<12_kata": round(100 * sum(l < 12 for l in slens) / len(slens), 1) if slens else 0,
    }
    di = sum(is_passive_di(w) for w in ws)
    me = sum(is_active_me(w) for w in ws)
    res["pasif_di_per_1000"] = per_k(di, n)
    res["aktif_me_per_1000"] = per_k(me, n)
    res["rasio_pasif_di_vs_aktif_me"] = round(di / me, 2) if me else None
    for k, p in PATTERNS.items():
        res[k + "_per_1000"] = per_k(len(re.findall(p, low)), n)
    for k, ch in MARKS.items():
        res[k + "_per_1000"] = per_k(body.count(ch), n)
    en = english_terms(ws)
    res["istilah_inggris_per_1000"] = per_k(len(en), n)
    # kalimat yang diawali kata penghubung
    starts = [s.split()[0].lower().strip(",") for s in sents if s.split()]
    res["pct_kalimat_diawali_penghubung"] = round(
        100 * sum(st in {"namun", "selain", "oleh", "dengan", "hal", "sehingga", "adapun", "berdasarkan", "selanjutnya", "kemudian", "sementara", "meskipun", "walaupun", "akan", "dalam", "pada"} for st in starts) / len(starts), 1
    ) if starts else 0
    return res, en


def corpus(folder: str):
    rows = {}
    all_en = {}
    for f in sorted(Path(folder).glob("*.raw")):
        text = f.read_text(errors="ignore")
        r, en = measure(body_of(text))
        rows[f.stem] = r
        for w in en:
            all_en[w] = all_en.get(w, 0) + 1
    keys = list(next(iter(rows.values())).keys())
    avg = {k: round(mean(r[k] for r in rows.values() if r[k] is not None), 2) for k in keys}
    top_en = sorted(all_en.items(), key=lambda x: -x[1])[:60]
    return {"per_artikel": rows, "rata2": avg, "istilah_inggris_teratas": top_en}


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "corpus":
        print(json.dumps(corpus(sys.argv[2]), ensure_ascii=False, indent=1))
    else:
        out = {}
        for p in sys.argv[2:]:
            r, en = measure(Path(p).read_text())
            r["contoh_istilah_inggris"] = sorted(set(en))[:40]
            out[Path(p).stem] = r
        print(json.dumps(out, ensure_ascii=False, indent=1))
