#!/usr/bin/env python3
"""Pemeriksa berkas bab repo ini (Standar Clevora v1 + perluasan) dan rujukan.json.

Pakai: python3 skema/cek-bab.py <folder bab> [<folder bab> ...]

Memeriksa:
- <id-bab>.json terhadap skema/materi-bab.schema.json (v1 + perluasan)
- rujukan.json terhadap skema/rujukan.schema.json
- aturan isi yang tidak bisa diperiksa skema: id unik, kunci ada di pilihan,
  pilihan bergambar tidak dicampur, kelas 1-3 maks 3 pilihan, sisi kanan
  pasangkan unik, varian dalam satu slot satu jenis dan tidak kembar,
  panjang kalimat dan label, kata yang dihindari, kecocokan rujukan.json
  dengan berkas bab (TP, materiId, varianId).

Galat = harus diperbaiki. Saran = sebaiknya diperbaiki.
Pemeriksa ini pelengkap; cek-materi.mjs (v1) tetap pemeriksa resmi app
setelah diperbarui untuk perluasan.
"""
import json
import re
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:  # pragma: no cover
    sys.exit("Butuh paket jsonschema: pip install jsonschema")

AKAR = Path(__file__).resolve().parent
SKEMA_BAB = json.loads((AKAR / "materi-bab.schema.json").read_text())
SKEMA_RUJ = json.loads((AKAR / "rujukan.schema.json").read_text())
KATA_HINDARI = re.compile(r"\b(salah(?! satu)|keliru|gagal|bodoh|poin|skor|level|nyawa|xp|streak|peringkat|koin)\b", re.I)


def kalimat(teks):
    return [k for k in re.split(r"(?<=[.?!])\s+", teks.strip()) if k]


def jumlah_kata(k):
    return len(re.findall(r"[^\s]+", k))


def periksa(folder):
    folder = Path(folder)
    galat, saran = [], []
    berkas_bab = [p for p in folder.glob("*.json") if p.name != "rujukan.json"]
    if len(berkas_bab) != 1:
        return [f"harus ada tepat satu berkas bab .json selain rujukan.json (ada {len(berkas_bab)})"], []
    bab_path = berkas_bab[0]
    data = json.loads(bab_path.read_text())
    for e in jsonschema.Draft202012Validator(SKEMA_BAB).iter_errors(data):
        galat.append(f"skema bab {'/'.join(map(str, e.path))}: {e.message[:200]}")
    bab = data.get("bab", {})
    if bab_path.stem != bab.get("id"):
        galat.append(f"nama berkas {bab_path.name} tidak sama dengan bab.id {bab.get('id')}")
    if bab.get("id") != f"{bab.get('mapel')}-{bab.get('kelas')}-{bab.get('nomor')}":
        galat.append("bab.id harus mapel-kelas-nomor")
    rendah = bab.get("kelas", 9) <= 3
    batas_kal = 12 if rendah else 20
    batas_lab = 5 if rendah else 8

    ids = {}

    def catat_id(i, tempat):
        if i in ids:
            galat.append(f"id ganda '{i}' ({tempat} dan {ids[i]})")
        ids[i] = tempat

    def teks_anak(teks, tempat):
        if KATA_HINDARI.search(teks):
            saran.append(f"{tempat}: hindari kata '{KATA_HINDARI.search(teks).group(0)}'")
        if re.search(r"https?://|www\.", teks):
            galat.append(f"{tempat}: ada tautan")
        for k in kalimat(teks):
            if jumlah_kata(k) > batas_kal:
                saran.append(f"{tempat}: kalimat {jumlah_kata(k)} kata (> {batas_kal}): {k}")

    for m in data.get("materi", []):
        catat_id(m["id"], "materi")
        for t in m.get("penjelasan", []) + m.get("contoh", []):
            teks_anak(t, f"materi {m['id']}")
    for k in data.get("kataKunci", []):
        teks_anak(k["arti"], f"kataKunci {k['kata']}")

    varian_ids = []
    for p in data.get("latihan", {}).get("putaran", []):
        catat_id(p["id"], "putaran")
        for s in p.get("slot", []):
            catat_id(s["id"], "slot")
            if len(s.get("ringkas", "").split()) > 6:
                saran.append(f"slot {s['id']}: ringkas lebih dari 6 kata")
            jenis = {v.get("jenis") for v in s.get("varian", [])}
            if len(jenis) > 1:
                galat.append(f"slot {s['id']}: jenis varian dicampur {jenis}")
            sidik = set()
            for v in s.get("varian", []):
                vid = v.get("id")
                catat_id(vid, "varian")
                varian_ids.append(vid)
                tanpa_id = json.dumps({k: x for k, x in v.items() if k != "id"}, sort_keys=True)
                if tanpa_id in sidik:
                    galat.append(f"varian {vid}: sama persis dengan varian lain di slot")
                sidik.add(tanpa_id)
                for kol in ("tanya", "petunjuk", "alasan", "cerita"):
                    if kol in v:
                        teks_anak(v[kol], f"varian {vid}.{kol}")
                if v.get("jenis") == "pilihan":
                    pil = v.get("pilihan", [])
                    if rendah and len(pil) > 3:
                        galat.append(f"varian {vid}: kelas 1-3 paling banyak 3 pilihan")
                    pid = [x["id"] for x in pil]
                    if len(set(pid)) != len(pid):
                        galat.append(f"varian {vid}: id pilihan ganda")
                    if v.get("kunci") not in pid:
                        galat.append(f"varian {vid}: kunci '{v.get('kunci')}' tidak ada di pilihan")
                    bergambar = [("gambar" in x) for x in pil]
                    if any(bergambar) and not all(bergambar):
                        galat.append(f"varian {vid}: pilihan bergambar dan tanpa gambar dicampur")
                    for x in pil:
                        if len(x["label"].split()) > batas_lab:
                            saran.append(f"varian {vid}: label '{x['label']}' > {batas_lab} kata")
                elif v.get("jenis") == "pasangkan":
                    kanan = [x["kanan"] for x in v.get("pasangan", [])]
                    if len(set(kanan)) != len(kanan):
                        galat.append(f"varian {vid}: sisi kanan pasangkan tidak unik")
                    kiri = [x["kiri"] for x in v.get("pasangan", [])]
                    if len(set(kiri)) != len(kiri):
                        galat.append(f"varian {vid}: sisi kiri pasangkan tidak unik")
                elif v.get("jenis") == "urutkan":
                    b = v.get("butir", [])
                    if len(set(b)) != len(b):
                        galat.append(f"varian {vid}: butir urutkan kembar")
    for t in data.get("rangkuman", []):
        teks_anak(t, "rangkuman")

    ruj_path = folder / "rujukan.json"
    if not ruj_path.exists():
        galat.append("rujukan.json tidak ada")
    else:
        ruj = json.loads(ruj_path.read_text())
        for e in jsonschema.Draft202012Validator(SKEMA_RUJ).iter_errors(ruj):
            galat.append(f"skema rujukan {'/'.join(map(str, e.path))}: {e.message[:200]}")
        if ruj.get("babId") != bab.get("id"):
            galat.append("rujukan.babId tidak sama dengan bab.id")
        tp_ruj = [t["teks"] for t in ruj.get("tujuanPembelajaran", [])]
        if tp_ruj != bab.get("tujuan"):
            galat.append("rujukan.tujuanPembelajaran tidak sama dengan bab.tujuan")
        materi_ids = {m["id"] for m in data.get("materi", [])}
        dipakai = set()
        for sb in ruj.get("subbab", []):
            for mid in sb.get("materiId", []):
                dipakai.add(mid)
                if mid not in materi_ids:
                    galat.append(f"rujukan subbab {sb['kode']}: materiId '{mid}' tidak ada")
            for n in sb.get("tujuanPembelajaran", []):
                if n > len(tp_ruj):
                    galat.append(f"rujukan subbab {sb['kode']}: TP nomor {n} tidak ada")
        if materi_ids - dipakai:
            saran.append(f"materi tanpa subbab di rujukan: {sorted(materi_ids - dipakai)}")
        soal_ids = [s["varianId"] for s in ruj.get("soal", [])]
        if sorted(soal_ids) != sorted(varian_ids):
            kurang = set(varian_ids) - set(soal_ids)
            lebih = set(soal_ids) - set(varian_ids)
            galat.append(f"rujukan.soal tidak cocok dengan varian (kurang {sorted(kurang)}, lebih {sorted(lebih)})")
    return galat, saran


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ada_galat = False
    for f in sys.argv[1:]:
        g, s = periksa(f)
        tanda = "✗" if g else "✓"
        print(f"{tanda} {f} — {len(g)} galat, {len(s)} saran")
        for x in g:
            print("  galat ", x)
        for x in s:
            print("  saran ", x)
        ada_galat |= bool(g)
    sys.exit(1 if ada_galat else 0)


if __name__ == "__main__":
    main()
