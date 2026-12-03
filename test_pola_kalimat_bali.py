#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Unit test pemeriksa pola kalimat Bahasa Bali (aktif, pasif, eksistensial, varian ejaan, kamus).
Jalankan:  python -m unittest test_pola_kalimat_bali -v   (atau: python test_pola_kalimat_bali.py)"""
import os
import tempfile
import unittest

import pola_kalimat_bali as P


def cek(kalimat):
    return P.periksa_kalimat(kalimat, cetak=False)


class TestStrukturPDA(unittest.TestCase):
    def test_jumlah(self):
        self.assertEqual(len(P.VARIABLES), 22)
        self.assertEqual(len(P.PRODUCTIONS), 72)
        self.assertEqual(len(P.TERMINALS), 21)
        self.assertEqual(len(P.TRANSITIONS), 93)
        self.assertEqual(len(P.TRANSITIONS), len(P.PRODUCTIONS) + len(P.TERMINALS))

    def test_format_transisi_dosen(self):
        for rd, pop, push, label, pno in P.TRANSITIONS:
            if pno:   # ε, A / α
                self.assertTrue(label.startswith(f"ε, {pop} / "))
            else:     # a, a / ε
                self.assertEqual(label, f"{rd}, {rd} / ε")

    def test_semua_simbol_terdefinisi_tanpa_rekursi_kiri_dan_epsilon(self):
        for a, al, _ in P.PRODUCTIONS:
            self.assertIn(a, P.VARIABLES)
            self.assertTrue(al, f"produksi ε pada {a}")
            self.assertNotEqual(al[0], a, f"rekursi kiri langsung pada {a}")
            for x in al:
                self.assertTrue(x in P.VARIABLES or x in P.TERMINALS, x)

    def test_ukuran_kamus(self):
        self.assertGreaterEqual(P.JUMLAH_KATA_BAWAAN, 800)
        self.assertEqual([t for t, _ in P.KAMUS_SEMUA["teken"]], ["pk", "cc", "in"])


class TestKalimatPengguna(unittest.TestCase):
    """Kalimat yang dicoba pengguna dan sebelumnya ditolak."""
    def test_kakau_melaib_ke_alase(self):
        self.assertEqual(cek("i kakau melaib ke alase"), (True, "AKTIF S-P-K"))

    def test_siap_selem_metaluh(self):
        self.assertEqual(cek("i siap selem metaluh"), (True, "AKTIF S-P"))

    def test_ada_kone_tuturan_satua(self):
        self.assertEqual(cek("Ada kone tuturan satua I Lutung teken I Kekua"), (True, "EKSISTENSIAL P-S"))
        self.assertEqual(cek("Ade kone tuturan satua I Lutung teken I Kekua"), (True, "EKSISTENSIAL P-S"))
        self.assertEqual(cek("Ada tuturan satua I Lutung teken I Kekua."), (True, "EKSISTENSIAL P-S"))

    def test_frasa_nomina_saja(self):
        for k in ["I Lutung teken I Kekua", "satua I Lutung teken I Kekua",
                  "tuturan satua I Lutung teken I Kekua"]:
            ok, info = cek(k)
            self.assertFalse(ok, k)
            self.assertIn("frasa nomina, bukan kalimat lengkap", info)

    def test_kone_tanpa_ada_bukan_kalimat(self):
        ok, info = cek("kone tuturan satua I Lutung teken I Kekua")
        self.assertFalse(ok)
        self.assertNotIn("POS tagging gagal", info)


class TestAktif(unittest.TestCase):
    def test_enam_pola_aktif(self):
        for k, harap in [("I Kakua pules.", "AKTIF S-P"), ("I Lutung ngalih biu.", "AKTIF S-P-O"),
                         ("Pan Brayut megae di carik.", "AKTIF S-P-K"),
                         ("I Cupak ngajak I Grantang ka alas.", "AKTIF S-P-O-K"),
                         ("I Grantang dadi raja di Gelgel.", "AKTIF S-P-Pel-K"),
                         ("Men Brayut meliang pianakne baju di peken ibi.", "AKTIF S-P-O-Pel-K")]:
            self.assertEqual(cek(k), (True, harap), k)

    def test_teken_sebagai_kata_depan(self):
        self.assertEqual(cek("Anake sane meli siap sane selem ento ngomong teken I Cupak."),
                         (True, "AKTIF S-P-K"))
        self.assertEqual(cek("I Kekua ngidih biu teken I Lutung."), (True, "AKTIF S-P-O-K"))

    def test_frasa_setara(self):
        self.assertEqual(cek("I Lutung teken I Kekua masuitra."), (True, "AKTIF S-P"))
        self.assertEqual(cek("I Bawang lan I Kesuna majalan ka peken."), (True, "AKTIF S-P-K"))
        self.assertEqual(cek("Men Brayut meli baas muah jukut."), (True, "AKTIF S-P-O"))

    def test_majemuk_atribut_bilangan(self):
        self.assertEqual(cek("Men Brayut ngelah pianak telulas."), (True, "AKTIF S-P-O"))
        self.assertEqual(cek("Kedis cangak ento makeber."), (True, "AKTIF S-P"))
        self.assertEqual(cek("Pan Brayut ngubuh siap aukud."), (True, "AKTIF S-P-O"))
        self.assertEqual(cek("Ia magae telung tiban di puri.")[0], True)

    def test_partikel_dan_kata_ulang(self):
        self.assertEqual(cek("I Kekua sebet pesan."), (True, "AKTIF S-P"))
        self.assertEqual(cek("I Lutung kone loba."), (True, "AKTIF S-P"))
        self.assertEqual(cek("Pianakne ento cenik-cenik."), (True, "AKTIF S-P"))

    def test_pembuka_dan_keterangan_awal(self):
        self.assertEqual(cek("Ibi I Lutung luas ka tegal."), (True, "AKTIF K-S-P-K"))
        self.assertEqual(cek("Laut I Lutung menek ka punyan biune."), (True, "AKTIF S-P-K"))
        self.assertEqual(cek("Sedek dina anu I Lutung ngajak I Kekua ka tegal."), (True, "AKTIF K-S-P-O-K"))
        self.assertEqual(cek("Uli dugas ento I Lutung tusing taen buin masuitra ajak I Kekua."),
                         (True, "AKTIF K-S-P-K"))

    def test_eksistensial(self):
        self.assertEqual(cek("Ada kone anak tiwas di desa Gelgel."), (True, "EKSISTENSIAL P-S-K"))
        self.assertEqual(cek("Ia ada di umah."), (True, "AKTIF S-P-K"))

    def test_aktif_tidak_valid(self):
        for k in ["I Kakua ngalih.", "I Kakua majalan biu.", "I Grantang dadi raja.",
                  "I Lutung kedek lan I Kakua ngeling.", "I Cupak ngajak I Grantang ento ento.",
                  "I Lutung laut menek.", "Ngalih biu I Lutung."]:
            self.assertFalse(cek(k)[0], k)


class TestPasif(unittest.TestCase):
    def test_pasif_tanpa_pelaku(self):
        self.assertEqual(cek("Jajane belina."), (True, "PASIF S-P"))
        self.assertEqual(cek("Baase katumbas."), (True, "PASIF S-P"))

    def test_pasif_dengan_pelaku(self):
        self.assertEqual(cek("Biune daara teken I Lutung."), (True, "PASIF S-P-Pelaku"))
        self.assertEqual(cek("Siap ane selem ento belina baan Pan Brayut."), (True, "PASIF S-P-Pelaku"))

    def test_pasif_dengan_keterangan(self):
        self.assertEqual(cek("Siape suba ajaka ka tegal."), (True, "PASIF S-P-K"))

    def test_pasif_dengan_pelaku_dan_keterangan(self):
        self.assertEqual(cek("Baju ento kabeli olih Men Brayut di peken."), (True, "PASIF S-P-Pelaku-K"))
        self.assertEqual(cek("Celenge kaubuh teken Pan Brayut di carik ibi."), (True, "PASIF S-P-Pelaku-K"))

    def test_anak_kalimat_pasif(self):
        self.assertEqual(cek("Baas ane katumbas olih meme mael."), (True, "AKTIF S-P"))
        self.assertEqual(cek("Jaja ane gaena olih meme ento kaadep di peken."), (True, "PASIF S-P-K"))

    def test_anak_kalimat_pasif_bersarang(self):
        self.assertEqual(cek("Biu ane alihina teken anak ane ajaka teken I Cupak nasak."),
                         (True, "AKTIF S-P"))
        self.assertEqual(cek("I Lutung naar biu ane jemaka olih anak ane tulungina teken I Kakua."),
                         (True, "AKTIF S-P-O"))

    def test_pasif_tidak_valid(self):
        for k in ["Belina teken Men Brayut.",          # tanpa subjek
                  "Kabeli olih meme.",                 # tanpa subjek
                  "Biune daara teken.",                # pk tanpa FN
                  "Baju ento kabeli olih di peken.",   # pk tanpa FN, langsung keterangan
                  "Siape belina Pan Brayut.",          # pelaku tanpa penanda
                  "I Lutung naar biu olih I Kakua.",   # pk pada kalimat aktif
                  "Baju olih Men Brayut kabeli.",      # urutan salah
                  "Biune daara olih I Lutung olih I Kakua."]:  # dua pelaku
            ok, _ = cek(k)
            self.assertFalse(ok, k)

    def test_pesan_penolakan(self):
        self.assertIn("harus diikuti frasa nomina", cek("Biune daara teken.")[1])
        self.assertIn("tidak memiliki subjek", cek("Belina teken Men Brayut.")[1])
        self.assertIn("kalimat majemuk", cek("I Lutung kedek lan I Kakua ngeling.")[1])


class TestKamusDanVarian(unittest.TestCase):
    def test_varian_ejaan(self):
        for w, dasar in [("metaluh", "mataluh"), ("melaib", "malaib"), ("kekua", "kekua"),
                         ("ade", "ada"), ("satwa", "satua"), ("mesatua", "masatua"), ("ke", "ke")]:
            t = P.tag_kata(w)
            self.assertIsNotNone(t, w)
            self.assertEqual(t[0], P.KAMUS_SEMUA[dasar], w)

    def test_akhiran_dengan_varian(self):
        self.assertEqual(P.tag_kata("alase")[0][0][0], "nn")
        self.assertEqual(P.tag_kata("kekuane")[0][0][0], "nn")
        self.assertEqual(P.tag_kata("satwane")[0][0][0], "nn")

    def test_huruf_besar_kecil(self):
        self.assertEqual(cek("I LUTUNG NGALIH BIU."), (True, "AKTIF S-P-O"))

    def test_semua_kata_tak_dikenal_dilaporkan_dengan_saran(self):
        ok, info = cek("Meongg ngalih bikull.")
        self.assertFalse(ok)
        self.assertIn("'meongg'", info)
        self.assertIn("'bikull'", info)
        self.assertIn("meong", info)
        self.assertIn("bikul", info)
        self.assertIn("tambah <kata> <tag>", info)

    def test_nama_tebakan_sesudah_artikel(self):
        self.assertEqual(cek("I Meng Kuuk ngalih siap."), (True, "AKTIF S-P-O"))
        kata = P.tokenisasi("i kakau melaib")
        self.assertEqual(kata[1].tag, "nnp")
        self.assertIn("kakua", kata[1].catatan)

    def test_kata_di_luar_cakupan(self):
        ok, info = cek("Yen I Lutung teka, I Kakua mulih.")
        self.assertFalse(ok)
        self.assertIn("kalimat majemuk", info)


class TestKamusTambahan(unittest.TestCase):
    KATA = "zzngrebut"

    def tearDown(self):
        P.KAMUS_SEMUA.pop(self.KATA, None)
        P.KAMUS.pop(self.KATA, None)

    def test_tambah_kata_dan_simpan(self):
        self.assertFalse(cek(f"I Lutung {self.KATA} biu.")[0])
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "kamus_tambahan.txt")
            pesan = P.tambah_kata(self.KATA, "vt", "merebut", path)
            self.assertIn("ditambahkan", pesan)
            self.assertEqual(cek(f"I Lutung {self.KATA} biu."), (True, "AKTIF S-P-O"))
            with open(path, encoding="utf-8") as f:
                self.assertIn(f"vt: {self.KATA}=merebut", f.read())
            # file bisa dimuat ulang tanpa duplikasi
            self.assertEqual(P.muat_kamus_tambahan(path), 0)

    def test_tag_tidak_valid(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                P.tambah_kata(self.KATA, "xx", "-", os.path.join(d, "k.txt"))


class TestLainnya(unittest.TestCase):
    def test_contoh_bawaan(self):
        for k, harap in P.CONTOH:
            ok, info = cek(k)
            self.assertEqual(info if ok else None, harap, k)

    def test_satwa_lutung(self):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "contoh_satwa_lutung.txt")
        with open(path, encoding="utf-8") as f:
            kal = P.pecah_kalimat(f.read())
        hasil = [cek(k)[0] for k in kal]
        self.assertEqual(len(hasil), 18)
        self.assertGreaterEqual(sum(hasil), 16)


if __name__ == "__main__":
    unittest.main(verbosity=2)
