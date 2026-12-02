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
NAMA_TAG = {t: f"{t} ({d.split(' (')[0]})" for t, d in TAGS.items()}
VERBA = ("vi", "vt", "vp", "vd", "vpas")


def jelaskan(kata, pos, expect, hanya_fn=False):
    tags = [k.tag for k in kata]
    msgs = []
    if hanya_fn:
        msgs.append("Ini frasa nomina, bukan kalimat lengkap (belum ada predikat). "
                    "Tambahkan predikat, mis. '… majalan ka alas', atau awali dengan 'Ada kone …'.")
        return msgs
    if pos < len(kata):
        k = kata[pos]
        msgs.append(f"PDA macet pada kata ke-{pos + 1} '{k.teks}' [{k.tag}].")
    else:
        msgs.append("Kalimat berakhir sebelum struktur lengkap.")
    exp = sorted(e for e in expect if e != "(akhir kalimat)")
    if expect:
        daftar = ", ".join(exp) + (", atau akhir kalimat" if "(akhir kalimat)" in expect else "")
        msgs.append(f"Yang diharapkan di posisi ini: {daftar}.")
    # petunjuk berdasarkan aturan pola
    verba = [i for i, t in enumerate(tags) if t in VERBA]
    if not verba and "jj" not in tags and "ada" not in tags:
        msgs.append("Petunjuk: tidak ditemukan predikat (kata kerja/sifat/'ada').")
    if tags and tags[0] == "par":
        msgs.append(f"Petunjuk: partikel '{kata[0].teks}' tidak bisa membuka kalimat; "
                    f"mulai dengan subjek atau 'Ada {kata[0].teks} …'.")
    if tags and tags[0] in VERBA + ("pk",):
        msgs.append("Petunjuk: kalimat tidak memiliki subjek di awal.")
    if pos < len(kata) and tags[pos] in ("vi", "vt", "vp", "vd") and pos > 0 and \
            any(t in ("vi", "vt", "vp", "vd") for t in tags[:pos]) and "sc" not in tags[:pos]:
        msgs.append("Petunjuk: ada lebih dari satu predikat — kemungkinan kalimat majemuk "
                    "(di luar cakupan kalimat tunggal).")
    if pos < len(kata) and tags[pos] == "cc" and any(t in VERBA for t in tags[:pos]):
        msgs.append(f"Petunjuk: kata hubung '{kata[pos].teks}' sesudah predikat menggabungkan dua klausa — "
                    "kalimat majemuk di luar cakupan (kata hubung hanya untuk frasa nomina setara).")
    if pos < len(kata) and pos > 0 and tags[pos] == "kh":
        msgs.append(f"Petunjuk: kata penghubung '{kata[pos].teks}' hanya didukung di awal kalimat.")
    if pos >= len(kata) and verba:
        v = tags[verba[-1]]
        nama = kata[verba[-1]].teks
        if v == "vt":
            msgs.append(f"Petunjuk: '{nama}' adalah kata kerja transitif, butuh OBJEK.")
        elif v == "vp":
            msgs.append(f"Petunjuk: '{nama}' adalah kata kerja berpelengkap; pola S-P-Pel-K "
                        "membutuhkan PELENGKAP dan KETERANGAN.")
        elif v == "vd":
            msgs.append(f"Petunjuk: '{nama}' adalah kata kerja dwitransitif; pola S-P-O-Pel-K "
                        "membutuhkan OBJEK, PELENGKAP, dan KETERANGAN.")
    if pos < len(kata) and pos > 0 and tags[pos] in ("nn", "nnp", "art", "prp") and \
            tags[pos - 1] == "vi":
        msgs.append(f"Petunjuk: '{kata[pos - 1].teks}' adalah kata kerja intransitif, "
                    "tidak boleh diikuti objek (gunakan kata depan untuk keterangan).")
    if tags and tags[-1] == "pk" and pos >= len(kata) - 1:
        msgs.append(f"Petunjuk: penanda pelaku '{kata[-1].teks}' harus diikuti frasa nomina (pelaku).")
    for i, t in enumerate(tags):
        if t == "pk" and "vpas" not in tags[:i] and (len(kata[i].pilihan) == 1 or i < pos):
            msgs.append(f"Petunjuk: penanda pelaku '{kata[i].teks}' hanya dipakai sesudah kata kerja "
                        "pasif (ka-/-a), mis. '… belina olih Men Brayut'.")
            break
    if pos < len(kata) and pos > 0 and tags[pos] in ("nn", "nnp", "art", "prp") and \
            tags[pos - 1] == "vpas":
        msgs.append(f"Petunjuk: '{kata[pos - 1].teks}' adalah kata kerja pasif; pelaku ditulis "
                    "dengan penanda olih/teken/baan, bukan langsung sesudah kata kerja.")
    if pos < len(kata) and tags[pos] == "dt" and pos > 0 and tags[pos - 1] == "dt":
        msgs.append("Petunjuk: penunjuk 'ento/ene' lebih banyak daripada frasa yang bisa ditutupnya.")
    return msgs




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
