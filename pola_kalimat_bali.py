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
def kombinasi_tag(kata, batas=256):
    return itertools.islice(itertools.product(*[k.pilihan for k in kata]), batas)


def coba_penandaan(kata, batas=64):
    """Kata bertag ganda (mis. 'teken' = pk/cc/in):
    1) coba kombinasi tag sesuai prioritas (maks. `batas`), ambil yang pertama diterima;
    2) jika belum ada, PDA memilih tag sendiri secara nondeterministik (semua kombinasi);
    3) jika tetap ditolak, laporkan jalur terjauh dari semua kombinasi.
    Tag terpilih disimpan ke objek Kata."""
    if any(len(k.pilihan) > 1 for k in kata):
        for kombinasi in kombinasi_tag(kata, batas):
            sym = [t for t, _ in kombinasi]
            ok, path, pos, expect = run_pda(sym, diagnosa=False)
            if ok:
                for k, (t, a) in zip(kata, kombinasi):
                    k.tag, k.arti = t, a
                return ok, path, pos, expect, sym
    ok, path, pos, expect = run_pda([tuple(t for t, _ in k.pilihan) for k in kata])
    sym = tag_dari_jalur(path, kata)
    for k, t in zip(kata, sym):
        k.tag, k.arti = next((tt, a) for tt, a in k.pilihan if tt == t)
    return ok, path, pos, expect, sym


def hanya_frasa_nomina(kata):
    """True jika (salah satu penandaan) seluruh masukan adalah satu frasa nomina FN."""
    return run_pda([tuple(t for t, _ in k.pilihan) for k in kata], awal="FN", diagnosa=False)[0]


def periksa_kalimat(kalimat, verbose=False, cetak=True):
    """Kembalikan (diterima: bool, pola atau alasan)."""
    try:
        kata = tokenisasi(kalimat)
    except KataTakDikenal as ex:
        if cetak:
            print("  HASIL  : DITOLAK ✗ (POS tagging gagal)\n   -", ex)
        return False, f"POS tagging gagal: {ex}"
    if not kata:
        return False, "kalimat kosong"
    ok, path, pos, expect, sym = coba_penandaan(kata)
    if cetak:
        print("  Kata   :", " · ".join(f"{k.teks}/{k.tag}" for k in kata))
        catatan = [k.catatan for k in kata if k.penting]
        if catatan:
            print("  Catatan:", "; ".join(catatan))
        print("  Σ*     :", " ".join(sym))
        if verbose:
            print()
            print(tabel_langkah(sym, path))
            print()
    if ok:
        pola = pola_dari(path)
        if cetak:
            jenis, nama = pola.split(" ", 1)
            print(f"  HASIL  : DITERIMA ✓  kalimat {jenis}, pola {nama}  ({len(path)} langkah PDA)")
            if verbose:
                print("\n  Pohon urai:\n" + "\n".join("    " + x for x in pohon_urai(path, kata).splitlines()))
        return True, pola
    msgs = jelaskan(kata, pos, expect, hanya_frasa_nomina(kata))
    if cetak:
        print("  HASIL  : DITOLAK ✗ (tidak ada jalur PDA yang menghabiskan input dengan tumpukan kosong)")
        for m in msgs:
            print("   -", m)
    return False, " ".join(msgs)


def analisis_kalimat(kalimat):
    """Versi terstruktur dari periksa_kalimat (untuk GUI web). Tidak mencetak apa pun.
    Kembalikan dict: kalimat, diterima, jenis, pola, kata [(teks, tag, arti)], catatan,
    alasan (satu baris), langkah (jumlah), jejak [(langkah, sisa input, tumpukan, transisi)],
    terjauh (True jika jejak = percobaan terjauh sebelum ditolak)."""
    hasil = {"kalimat": kalimat.strip(), "diterima": False, "jenis": None, "pola": None,
             "kata": [], "catatan": [], "alasan": "", "langkah": 0, "jejak": [], "terjauh": False}
    try:
        kata = tokenisasi(kalimat)
    except KataTakDikenal as ex:
        hasil["alasan"] = f"POS tagging gagal: {ex}"
        return hasil
    if not kata:
        hasil["alasan"] = "kalimat kosong"
        return hasil
    ok, path, pos, expect, sym = coba_penandaan(kata)
    hasil["kata"] = [(k.teks, k.tag, k.arti) for k in kata]
    hasil["catatan"] = [k.catatan for k in kata if k.penting]
    jejak = [("0", fmt(sym), "S", "–")]
    for i, (kind, label, pno, p, stack) in enumerate(path, 1):
        jejak.append((str(i), fmt(sym[p:]) or "ε", fmt(stack) or "ε", label))
    hasil["jejak"], hasil["langkah"] = jejak, len(path)
    if ok:
        hasil["diterima"] = True
        hasil["jenis"], hasil["pola"] = pola_dari(path).split(" ", 1)
    else:
        hasil["terjauh"] = True
        hasil["alasan"] = " ".join(jelaskan(kata, pos, expect, hanya_frasa_nomina(kata)))
    return hasil


def analisis_satwa(teks):
    """Periksa semua kalimat dalam teks satwa; kembalikan (daftar hasil analisis_kalimat, ringkasan)."""
    daftar = [analisis_kalimat(k) for k in pecah_kalimat(teks)]
    n, d = len(daftar), sum(1 for h in daftar if h["diterima"])
    persen = f"{100 * d / n:.1f}".replace(".", ",") if n else "0"
    return daftar, {"jumlah": n, "diterima": d, "ditolak": n - d,
                    "teks": f"{d} dari {n} kalimat diterima ({persen}%)"}


def pecah_kalimat(teks):
    # baris yang diawali '#' adalah komentar/judul dan tidak diperiksa
    teks = " ".join(b for b in teks.splitlines() if not b.lstrip().startswith("#"))
    bagian = re.findall(r"[^.!?]+[.!?]*", teks)
    return [b.strip() for b in bagian if re.search(r"\w", b)]


def periksa_satwa(teks, verbose=False, simpan_ke=None):
    kal = pecah_kalimat(teks)
    hasil, per_pola = [], {}
    for i, k in enumerate(kal, 1):
        print(f"\n[{i}] {k}")
        ok, info = periksa_kalimat(k, verbose=verbose)
        hasil.append((k, ok, info))
        if ok:
            per_pola[info] = per_pola.get(info, 0) + 1
    n, d = len(hasil), sum(1 for h in hasil if h[1])
    print("\n" + "=" * 60)
    print("RINGKASAN PEMERIKSAAN SATWA")
    print(f"  Jumlah kalimat          : {n}")
    print(f"  Kalimat berpola (✓)     : {d}")
    print(f"  Kalimat tidak berpola (✗): {n - d}")
    if n:
        print(f"  Tingkat keberhasilan    : {d}/{n} = {d / n:.3f} ({100 * d / n:.1f}%)")
    for p in DAFTAR_POLA + sorted(set(per_pola) - set(DAFTAR_POLA)):
        if p in per_pola:
            print(f"    {p:<24}: {per_pola[p]}")
    if simpan_ke:
        with open(simpan_ke, "w", encoding="utf-8") as f:
            f.write(teks.rstrip() + "\n\n--- HASIL PEMERIKSAAN POLA KALIMAT ---\n")
            for i, (k, ok, info) in enumerate(hasil, 1):
                f.write(f"{i}. {k}\n   -> {'kalimat ' + info.replace(' ', ', pola ', 1) if ok else 'TIDAK BERPOLA: ' + info}\n")
            if n:
                f.write(f"\nTingkat keberhasilan: {d}/{n} = {100 * d / n:.1f}%\n")
        print(f"  Hasil disimpan ke       : {simpan_ke}")
    return hasil


CONTOH = [  # (kalimat, "JENIS pola" yang diharapkan, atau None jika harus ditolak)
    # --- aktif (6 pola jurnal) ---
    ("I Kakua pules.", "AKTIF S-P"),
    ("Men Brayut sebet.", "AKTIF S-P"),
    ("I Lutung ngalih biu.", "AKTIF S-P-O"),
    ("Pan Brayut megae di carik.", "AKTIF S-P-K"),
    ("I Cupak ngajak I Grantang ka alas.", "AKTIF S-P-O-K"),
    ("I Grantang dadi raja di Gelgel.", "AKTIF S-P-Pel-K"),
    ("Men Brayut meliang pianakne baju di peken ibi.", "AKTIF S-P-O-Pel-K"),
    ("I Siap Selem suba mulih ka umahne.", "AKTIF S-P-K"),
    ("Anake sane meli siap sane selem ento ngomong teken I Cupak.", "AKTIF S-P-K"),
    ("I Cupak ngalih anak sane ngubuh siap sane selem.", "AKTIF S-P-O"),
    ("I Lutung naar biu sane nasak di punyane.", "AKTIF S-P-O-K"),
    # --- pasif (lengkara linaksana) ---
    ("Jajane belina.", "PASIF S-P"),
    ("Biune daara teken I Lutung.", "PASIF S-P-Pelaku"),
    ("Siape suba ajaka ka tegal.", "PASIF S-P-K"),
    ("Baju ento kabeli olih Men Brayut di peken.", "PASIF S-P-Pelaku-K"),
    ("Siap ane selem ento belina baan Pan Brayut.", "PASIF S-P-Pelaku"),
    # --- anak kalimat relatif pasif (bersarang) ---
    ("Baas ane katumbas olih meme mael.", "AKTIF S-P"),
    ("Biu ane alihina teken anak ane ajaka teken I Cupak nasak.", "AKTIF S-P"),
    ("Jaja ane gaena olih meme ento kaadep di peken.", "PASIF S-P-K"),
    # --- pembuka satwa, eksistensial, frasa setara, partikel, varian ejaan ---
    ("Ada kone tuturan satua I Lutung teken I Kekua.", "EKSISTENSIAL P-S"),
    ("Ade kone tuturan satua I Lutung teken I Kekua.", "EKSISTENSIAL P-S"),
    ("Ada kone anak tiwas di desa Gelgel.", "EKSISTENSIAL P-S-K"),
    ("I Lutung teken I Kekua masuitra.", "AKTIF S-P"),
    ("i kakau melaib ke alase", "AKTIF S-P-K"),
    ("i siap selem metaluh", "AKTIF S-P"),
    ("Ibi I Lutung luas ka tegal.", "AKTIF K-S-P-K"),
    ("Laut I Lutung menek ka punyan biune.", "AKTIF S-P-K"),
    ("I Kekua sebet pesan.", "AKTIF S-P"),
    ("Men Brayut ngelah pianak telulas.", "AKTIF S-P-O"),
    ("I Kekua ngidih biu teken I Lutung.", "AKTIF S-P-O-K"),
    ("Uli dugas ento I Lutung tusing taen buin masuitra ajak I Kekua.", "AKTIF K-S-P-K"),
    # --- harus ditolak ---
    ("I Lutung teken I Kekua.", None),
    ("I Kakua ngalih.", None),
    ("I Kakua majalan biu.", None),
    ("I Grantang dadi raja.", None),
    ("I Lutung kedek lan I Kakua ngeling.", None),
    ("I Cupak ngajak I Grantang ento ento.", None),
    ("Belina teken Men Brayut.", None),
    ("Biune daara teken.", None),
    ("Siape belina Pan Brayut.", None),
    ("I Lutung naar biu olih I Kakua.", None),
    ("Baju olih Men Brayut kabeli.", None),
    ("I Lutung laut menek.", None),
    ("Sakewala I Lutung tusing nyak ngemaang.", None),
]


def jalankan_uji(verbose):
    lulus = 0
    for i, (k, harap) in enumerate(CONTOH, 1):
        print(f"\n=== Contoh {i}: {k}")
        ok, info = periksa_kalimat(k, verbose=verbose)
        hasil = info if ok else None
        sesuai = hasil == harap
        lulus += sesuai
        print(f"  Harapan: {harap or 'DITOLAK'} -> {'SESUAI' if sesuai else 'TIDAK SESUAI!'}")
    print(f"\nRingkasan uji: {lulus}/{len(CONTOH)} contoh sesuai harapan.")
    return lulus == len(CONTOH)


def tampil_transisi():
    print("CFG G = (V, T, P, S)")
    print(f"  V = {{{', '.join(VARIABLES)}}}  ({len(VARIABLES)} variabel)")
    print(f"  T = Σ = {{{', '.join(TERMINALS)}}}  ({len(TERMINALS)} terminal)")
    print(f"  P ({len(PRODUCTIONS)} produksi):")
    for i, (a, al, lab) in enumerate(PRODUCTIONS, 1):
        print(f"  ({i:>2}) {a} → {fmt(al)}" + (f"    [{lab}]" if lab else ""))
    print(f"\nPDA M = ({{q}}, Σ, Γ = V ∪ Σ, δ, q, S, ∅) — {len(TRANSITIONS)} transisi:")
    for i, (_, _, _, label, pno) in enumerate(TRANSITIONS, 1):
        print(f"  δ{i:<3} {label:<26} {'produksi (' + str(pno) + ')' if pno else 'terminal'}")


def tampil_kamus():
    for t, d in TAGS.items():
        ws = sorted((w, a) for w, ps in KAMUS_SEMUA.items() for tg, a in ps if tg == t)
        print(f"\n[{t}] {d} — {len(ws)} kata")
        print("  " + ", ".join(f"{w} ({a})" for w, a in ws))
    n_entri = sum(len(v) for v in KAMUS_SEMUA.values())
    print(f"\nTotal: {len(KAMUS_SEMUA)} kata unik, {n_entri} entri kata-tag "
          f"(bawaan {JUMLAH_KATA_BAWAAN} kata / {JUMLAH_ENTRI_BAWAAN} entri; sisanya dari kamus_tambahan.txt).")
    print("Ditambah otomatis: bentuk -e/-ne/-nyane dari kata benda, dan varian ejaan "
          "(ma-/me-, ka-/ke-, pa-/pe-, akhir -a/-e, ua/wa, ia/ya), mis. metaluh → mataluh, kekua → kakua.")


BANTUAN = ("Perintah: 'v' tabel langkah on/off, 'uji' contoh bawaan, 'file <nama>' periksa file,\n"
           "          'tambah <kata> <tag> [arti]' tambah kata ke kamus (pakai _ untuk kata majemuk),\n"
           "          'tag' daftar tag, 'keluar'.")


def interaktif():
    print("Pemeriksa pola kalimat Bahasa Bali: aktif, pasif & eksistensial (CFG → PDA).")
    print("Ketik satu kalimat, atau tempel paragraf satwa (lebih dari satu kalimat).")
    print(BANTUAN + "\n")
    verbose = False
    while True:
        try:
            s = input("kalimat> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not s:
            continue
        low = s.lower()
        if low in ("keluar", "exit", "quit", "q"):
            break
        if low == "v":
            verbose = not verbose
            print("  tabel langkah:", "ON" if verbose else "OFF")
        elif low == "uji":
            jalankan_uji(False)
        elif low in ("tag", "bantuan", "help", "?"):
            print(BANTUAN)
            for t, d in TAGS.items():
                print(f"  {t:<5} {d}")
        elif low == "tambah" or low.startswith("tambah "):
            bag = s.split(None, 3)
            if len(bag) < 3:
                print("  Pemakaian: tambah <kata> <tag> [arti], mis. 'tambah kakau nn kura-kura'")
            else:
                try:
                    print("  " + tambah_kata(bag[1], bag[2].lower(), bag[3] if len(bag) > 3 else "-"))
                except (ValueError, OSError) as ex:
                    print("  Gagal menambah kata:", ex)
        elif low.startswith("file "):
            try:
                periksa_satwa(open(s[5:].strip(), encoding="utf-8").read(), verbose)
            except OSError as ex:
                print("  Gagal membuka file:", ex)
        elif len(pecah_kalimat(s)) > 1:
            periksa_satwa(s, verbose)
        else:
            periksa_kalimat(s, verbose=verbose)
        print()


def main(argv):
    verbose = "-v" in argv
    simpan = "--simpan" in argv
    args = [a for a in argv if a not in ("-v", "--simpan")]
    if not args:
        interaktif()
    elif args[0] == "--uji":
        sys.exit(0 if jalankan_uji(verbose) else 1)
    elif args[0] == "--transisi":
        tampil_transisi()
    elif args[0] == "--kamus":
        tampil_kamus()
    elif args[0] == "--file":
        if len(args) < 2:
            print("Pemakaian: --file <nama_file.txt> [-v] [--simpan]")
            sys.exit(2)
        nama = args[1]
        out = re.sub(r"(\.txt)?$", "_hasil.txt", nama, count=1) if simpan else None
        periksa_satwa(open(nama, encoding="utf-8").read(), verbose, out)
    else:
        teks = " ".join(args)
        if len(pecah_kalimat(teks)) > 1:
            periksa_satwa(teks, verbose)
        else:
            periksa_kalimat(teks, verbose=verbose)


if __name__ == "__main__":
    main(sys.argv[1:])

#
# <<< AKHIR BAGIAN 5 >>>
# (baris ini jangan diubah — pemisah agar git bisa menggabungkan tanpa bentrok)
