#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import difflib
import itertools
import os
import re
import sys

for _s in (sys.stdout, sys.stderr, sys.stdin):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass
sys.setrecursionlimit(20000)


# =====================================================================
# 1. KAMUS POS BAHASA BALI (basa Bali kepara/andap, kosakata satwa)
# =====================================================================

# >>> BAGIAN 1 diisi oleh: Kadek Hevan Pramana Wijaya <<<
# Tempel isi berkas pembagian/kadek/bagian1_kamus.py.txt di sini.
# Jangan mengubah penanda di atas dan di bawah.

# <<< AKHIR BAGIAN 1 >>>
# (baris ini jangan diubah — pemisah agar git bisa menggabungkan tanpa bentrok)


# ---------------------------------------------------------------------------
# Batas setelah bagian 1 — JANGAN UBAH baris-baris ini.
# Dibiarkan tetap sama di semua cabang supaya penggabungan git bersih.
# ---------------------------------------------------------------------------



# =====================================================================
# 2. CFG  G = (V, T, P, S)
# =====================================================================

# >>> BAGIAN 2 diisi oleh: Teman 1 <<<
# Tempel isi berkas pembagian/teman1/bagian2_cfg.py.txt
# di antara penanda ini dan baris «AKHIR BAGIAN 2» di bawah.
# Jangan mengubah penanda, judul bagian di atas, atau baris batas di luar penanda.
#

PRODUCTIONS = [  # (kiri, kanan, label: "K-" = keterangan di awal, jenis kalimat, atau nama pola)
    ("S", ("KAL",), None),
    ("S", ("kh", "KAL"), None),
    ("S", ("KET", "KAL"), "K-"),
    ("S", ("kh", "KET", "KAL"), "K-"),
    ("KAL", ("KAKTIF",), "AKTIF"),
    ("KAL", ("KPASIF",), "PASIF"),
    ("KAL", ("KADA",), "EKSISTENSIAL"),
    ("KAKTIF", ("FN", "PI"), "S-P"),
    ("KAKTIF", ("FN", "PI", "KET"), "S-P-K"),
    ("KAKTIF", ("FN", "PT", "FN"), "S-P-O"),
    ("KAKTIF", ("FN", "PT", "FN", "KET"), "S-P-O-K"),
    ("KAKTIF", ("FN", "PP", "PEL", "KET"), "S-P-Pel-K"),
    ("KAKTIF", ("FN", "PD", "FN", "PEL", "KET"), "S-P-O-Pel-K"),
    ("KPASIF", ("FN", "PPAS"), "S-P"),
    ("KPASIF", ("FN", "PPAS", "PELAKU"), "S-P-Pelaku"),
    ("KPASIF", ("FN", "PPAS", "KET"), "S-P-K"),
    ("KPASIF", ("FN", "PPAS", "PELAKU", "KET"), "S-P-Pelaku-K"),
    ("KADA", ("PADA", "FN"), "P-S"),
    ("KADA", ("PADA", "FN", "KET"), "P-S-K"),
    ("PADA", ("ada",), None),
    ("PADA", ("ada", "par"), None),
    ("PADA", ("MOD", "PADA"), None),
    ("PELAKU", ("pk", "FN"), None),
    ("FN", ("FD",), None),
    ("FN", ("FD", "cc", "FN"), None),
    ("FD", ("N",), None),
    ("FD", ("N", "dt"), None),
    ("FD", ("N", "sc", "AK"), None),
    ("FD", ("N", "sc", "AK", "dt"), None),
    ("N", ("nn",), None),
    ("N", ("nn", "NM"), None),
    ("N", ("art", "nnp"), None),
    ("N", ("art", "nn"), None),
    ("N", ("nnp",), None),
    ("N", ("prp",), None),
    ("N", ("num", "nn"), None),
    ("NM", ("MD",), None),
    ("NM", ("MD", "NM"), None),
    ("MD", ("nn",), None),
    ("MD", ("jj",), None),
    ("MD", ("num",), None),
    ("MD", ("nnp",), None),
    ("MD", ("art", "nnp"), None),
    ("MD", ("art", "nn"), None),
    ("AK", ("PI",), None),
    ("AK", ("PT", "FN"), None),
    ("AK", ("PP", "PEL"), None),
    ("AK", ("PPAS",), None),
    ("AK", ("PPAS", "PELAKU"), None),
    ("PEL", ("FN",), None),
    ("PEL", ("jj",), None),
    ("KET", ("KT",), None),
    ("KET", ("KT", "KET"), None),
    ("KT", ("in", "FN"), None),
    ("KT", ("in", "rb"), None),
    ("KT", ("rb",), None),
    ("PI", ("vi",), None),
    ("PI", ("jj",), None),
    ("PI", ("ada",), None),
    ("PI", ("vi", "par"), None),
    ("PI", ("jj", "par"), None),
    ("PI", ("MOD", "PI"), None),
    ("PT", ("vt",), None),
    ("PT", ("MOD", "PT"), None),
    ("PP", ("vp",), None),
    ("PP", ("MOD", "PP"), None),
    ("PD", ("vd",), None),
    ("PD", ("MOD", "PD"), None),
    ("PPAS", ("vpas",), None),
    ("PPAS", ("MOD", "PPAS"), None),
    ("MOD", ("adv",), None),
    ("MOD", ("par",), None),
]
VARIABLES = ["S", "KAL", "KAKTIF", "KPASIF", "KADA", "PADA", "FN", "FD", "N", "NM", "MD", "AK", "PEL",
             "PELAKU", "KET", "KT", "PI", "PT", "PP", "PD", "PPAS", "MOD"]
TERMINALS = list(TAGS)
ARTI_VAR = {"S": "kalimat (boleh diawali kata penghubung kh dan/atau keterangan)",
            "KAL": "inti kalimat", "KAKTIF": "kalimat aktif (6 pola jurnal)",
            "KPASIF": "kalimat pasif / lengkara linaksana", "KADA": "kalimat eksistensial 'ada ...'",
            "PADA": "predikat 'ada' (+ partikel/keterangan aspek)", "PELAKU": "pelaku pasif (pk + FN)",
            "PPAS": "predikat pasif", "FN": "frasa nomina (boleh setara: FN lan FN)",
            "FD": "frasa nomina dasar", "N": "inti frasa nomina", "NM": "pewatas nomina (1 atau lebih)",
            "MD": "satu pewatas (benda/sifat/bilangan/nama)", "AK": "anak kalimat relatif (tanpa subjek)",
            "PEL": "pelengkap", "KET": "keterangan (1 atau lebih)", "KT": "satu keterangan",
            "PI": "predikat intransitif/adjektival", "PT": "predikat transitif", "PP": "predikat berpelengkap",
            "PD": "predikat dwitransitif", "MOD": "kata keterangan aspek/modal atau partikel"}
JENIS = {"KAKTIF": "AKTIF", "KPASIF": "PASIF", "KADA": "EKSISTENSIAL"}


def fmt(seq):
    return " ".join(seq) if seq else "ε"


TRANSITIONS = []   # (baca, pop, push(tuple), label, no_produksi)
for _i, (_a, _al, _) in enumerate(PRODUCTIONS, 1):
    TRANSITIONS.append(("", _a, _al, f"ε, {_a} / {fmt(_al)}", _i))
for _t in TERMINALS:
    TRANSITIONS.append((_t, _t, (), f"{_t}, {_t} / ε", None))
BY_TOP = {}
for _tr in TRANSITIONS:
    BY_TOP.setdefault(_tr[1], []).append(_tr)

MIN = {t: 1 for t in TERMINALS}
MIN.update({v: 10 ** 9 for v in VARIABLES})
_ch = True
while _ch:
    _ch = False
    for _a, _al, _ in PRODUCTIONS:
        _m = sum(MIN[x] for x in _al)
        if _m < MIN[_a]:
            MIN[_a], _ch = _m, True

# FIRST set (untuk pesan "yang diharapkan")
FIRST = {t: {t} for t in TERMINALS}
FIRST.update({v: set() for v in VARIABLES})
_ch = True
while _ch:
    _ch = False
    for _a, _al, _ in PRODUCTIONS:
        _s = set()
        for x in _al:
            _s |= FIRST[x]
            if MIN[x] > 0:
                break
        if not _s <= FIRST[_a]:
            FIRST[_a] |= _s
            _ch = True


def first_of(stack):
    out = set()
    for x in stack:
        out |= FIRST[x]
        if MIN[x] > 0:
            return out
    return out | {"(akhir kalimat)"}


#
# <<< AKHIR BAGIAN 2 >>>
# (baris ini jangan diubah — pemisah agar git bisa menggabungkan tanpa bentrok)


# ---------------------------------------------------------------------------
# Batas setelah bagian 2 — JANGAN UBAH baris-baris ini.
# Dibiarkan tetap sama di semua cabang supaya penggabungan git bersih.
# ---------------------------------------------------------------------------



# =====================================================================
# 3. SIMULASI PDA (DFS + backtracking + memo + pemangkasan)
#    konfigurasi = (posisi input, tumpukan sebagai tuple; puncak = elemen pertama)
# =====================================================================

# >>> BAGIAN 3 diisi oleh: Teman 1 <<<
# Tempel isi berkas pembagian/teman1/bagian3_pda.py.txt
# di antara penanda ini dan baris «AKHIR BAGIAN 3» di bawah.
# Jangan mengubah penanda, judul bagian di atas, atau baris batas di luar penanda.
#

BATAS_LANGKAH_DIAGNOSA = 200_000   # batas konfigurasi saat menelusuri ulang tanpa pemangkasan


class _BatasTercapai(Exception):
    pass


def _cari(cand, pangkas, awal, batas=None):
    """DFS atas konfigurasi PDA. cand[i] = tuple tag yang mungkin untuk kata ke-i
    (transisi a, a / ε berlaku jika a termasuk cand[i])."""
    best = {"path": [], "key": (-1, 0, 0)}
    frontier = {"pos": -1, "expect": set()}
    gagal = set()
    hitung = [0]

    def dfs(pos, stack, path):
        hitung[0] += 1
        if batas and hitung[0] > batas:
            raise _BatasTercapai()
        key = (pos, -len(path), -len(stack))
        if key > best["key"]:
            best["path"], best["key"] = list(path), key
        if pos > frontier["pos"]:
            frontier["pos"], frontier["expect"] = pos, set()
        if pos == frontier["pos"]:
            frontier["expect"] |= first_of(stack)
        if pos == len(cand) and not stack:
            return list(path)
        if not stack or (pos, stack) in gagal:
            return None
        if pangkas and sum(MIN[x] for x in stack) > len(cand) - pos:
            gagal.add((pos, stack))
            return None
        top, rest = stack[0], stack[1:]
        for rd, pop, push, label, pno in BY_TOP.get(top, ()):
            if rd == "":
                r = dfs(pos, push + rest, path + [("exp", label, pno, pos, push + rest)])
            elif pos < len(cand) and rd in cand[pos]:
                r = dfs(pos + 1, rest, path + [("read", label, pno, pos + 1, rest)])
            else:
                continue
            if r is not None:
                return r
        gagal.add((pos, stack))
        return None

    res = dfs(0, (awal,), [])
    return res, best["path"], frontier["pos"], frontier["expect"]


def run_pda(sym, pangkas=True, awal="S", diagnosa=True):
    """Jalankan PDA. sym = barisan tag; setiap elemen boleh berupa tuple beberapa tag
    (kata bertag ganda), maka PDA memilih tag secara nondeterministik.
    Kembalikan (diterima, jalur, posisi terjauh, simbol yang diharapkan)."""
    cand = tuple(x if isinstance(x, tuple) else (x,) for x in sym)
    res, path, pos, expect = _cari(cand, pangkas, awal)
    if res is not None:
        return True, res, len(cand), set()
    if pangkas and diagnosa:
        # Ditolak: telusuri ulang TANPA pemangkasan panjang agar jalur terjauh & simbol yang
        # diharapkan benar-benar menunjukkan tempat macet (grammar tanpa rekursi kiri dan tanpa
        # produksi ε -> tetap berhenti); dibatasi agar kalimat sangat ambigu tetap cepat.
        try:
            _, path, pos, expect = _cari(cand, False, awal, BATAS_LANGKAH_DIAGNOSA)
        except _BatasTercapai:
            pass
    return False, path, pos, expect


def tag_dari_jalur(path, kata):
    """Tag yang dipilih PDA untuk tiap kata (dari transisi baca); kata yang belum terbaca: tag utama."""
    tags = [k.pilihan[0][0] for k in kata]
    for kind, label, _, pos, _ in path:
        if kind == "read":
            tags[pos - 1] = label.split(",")[0]
    return tags


def pola_dari(path):
    """'AKTIF S-P-O', 'PASIF S-P-Pelaku', 'EKSISTENSIAL P-S', atau dengan keterangan awal 'AKTIF K-S-P-K'."""
    label = [PRODUCTIONS[pno - 1][2] for kind, _, pno, _, _ in path
             if kind == "exp" and PRODUCTIONS[pno - 1][2]]
    jenis_set = set(JENIS.values())
    for i, lab in enumerate(label):
        if lab in jenis_set and i + 1 < len(label):
            awalan = "K-" if label[0] == "K-" else ""
            return f"{lab} {awalan}{label[i + 1]}"
    return None


DAFTAR_POLA = [f"{JENIS[a]} {lab}" for a, _, lab in PRODUCTIONS if a in JENIS]
DAFTAR_POLA += [p.replace(" ", " K-", 1) for p in list(DAFTAR_POLA)]

def tabel_langkah(sym, path):
    rows = [("0", fmt(sym), "S", "–", "S")]
    for k, (kind, label, pno, pos, stack) in enumerate(path, 1):
        d = f"⇒ {fmt(tuple(sym[:pos]) + stack)} ({pno})" if kind == "exp" else ""
        rows.append((str(k), fmt(sym[pos:]), fmt(stack), label, d))
    head = ("Langkah", "Sisa Input", "Tumpukan (puncak di kiri)", "Transisi", "Derivasi Terkiri")
    w = [max(len(r[i]) for r in rows + [head]) for i in range(5)]
    out = [" | ".join(h.ljust(w[i]) for i, h in enumerate(head)), "-+-".join("-" * x for x in w)]
    out += [" | ".join(c.ljust(w[i]) for i, c in enumerate(r)) for r in rows]
    return "\n".join(out)


def pohon_urai(path, kata=None):
    prods = iter(PRODUCTIONS[p - 1] for (k, _, p, _, _) in path if k == "exp")
    words = iter(kata or [])

    def build(s):
        if s not in VARIABLES:
            w = next(words, None)
            return (f"{s} ({w.teks})" if w else s, [])
        a, al, _ = next(prods)
        return (s, [build(x) for x in al] if al else [("ε", [])])

    def show(node, prefix="", last=True, root=True):
        lines = [node[0] if root else prefix + ("└── " if last else "├── ") + node[0]]
        np_ = "" if root else prefix + ("    " if last else "│   ")
        for i, ch in enumerate(node[1]):
            lines += show(ch, np_, i == len(node[1]) - 1, False)
        return lines
    return "\n".join(show(build("S")))


#
# <<< AKHIR BAGIAN 3 >>>
# (baris ini jangan diubah — pemisah agar git bisa menggabungkan tanpa bentrok)


# ---------------------------------------------------------------------------
# Batas setelah bagian 3 — JANGAN UBAH baris-baris ini.
# Dibiarkan tetap sama di semua cabang supaya penggabungan git bersih.
# ---------------------------------------------------------------------------



# =====================================================================
# 4. PENJELASAN PENOLAKAN
# =====================================================================

# >>> BAGIAN 4 diisi oleh: Teman 2 <<<
# Tempel isi berkas pembagian/teman2/bagian4_jelaskan.py.txt
# di antara penanda ini dan baris «AKHIR BAGIAN 4» di bawah.
# Jangan mengubah penanda, judul bagian di atas, atau baris batas di luar penanda.
#



#
# <<< AKHIR BAGIAN 4 >>>
# (baris ini jangan diubah — pemisah agar git bisa menggabungkan tanpa bentrok)


# ---------------------------------------------------------------------------
# Batas setelah bagian 4 — JANGAN UBAH baris-baris ini.
# Dibiarkan tetap sama di semua cabang supaya penggabungan git bersih.
# ---------------------------------------------------------------------------



# =====================================================================
# 5. ANTARMUKA
# =====================================================================

# >>> BAGIAN 5 diisi oleh: Teman 2 <<<
# Tempel isi berkas pembagian/teman2/bagian5_antarmuka.py.txt
# di antara penanda ini dan baris «AKHIR BAGIAN 5» di bawah.
# Jangan mengubah penanda, judul bagian di atas, atau baris batas di luar penanda.
#

#
# <<< AKHIR BAGIAN 5 >>>
# (baris ini jangan diubah — pemisah agar git bisa menggabungkan tanpa bentrok)
