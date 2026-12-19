#!/usr/bin/env python3
"""Membuat skema/materi-bab.schema.json dari Standar Clevora v1 + perluasan project.

Jalankan dari akar repo: python3 skema/buat-skema-perluasan.py
Berkas asli di skema/standar-clevora-v1/ tidak diubah.
"""
import copy, json, pathlib

akar = pathlib.Path(__file__).resolve().parent
s = json.loads((akar / "standar-clevora-v1" / "materi-bab.schema.json").read_text())
ID = "^[a-z0-9]+(-[a-z0-9]+)*$"

s["$id"] = "https://github.com/RansackerIP/Kurikulum_merdeka/skema/materi-bab.schema.json"
s["title"] = "Materi bab Clevora — Standar v1 + perluasan Kurikulum_merdeka"
s["description"] = ("Standar Clevora v1 dengan tiga perluasan (lihat skema/PERLUASAN.md): "
                    "tujuan tanpa batas 5, pilihan bergambar, dan soal jenis 'pasangkan'.")

bab = s["properties"]["bab"]["properties"]
# 1. Tujuan mengikuti buku: tanpa batas atas.
bab["tujuan"].pop("maxItems", None)
bab["tujuan"]["description"] = "Semua tujuan pembelajaran bab, persis sesuai Buku Guru (tanpa batas jumlah)."
# 2. Kode mapel.
bab["mapel"]["description"] = ("Kode mapel: mtk, ipas, bin, big, pancasila, pjok, musik, rupa, tari, teater, "
                               "islam, kristen, katolik, hindu, buddha, khonghucu, kepercayaan, kka.")
bab["mapel"]["enum"] = ["mtk", "ipas", "bin", "big", "pancasila", "pjok", "musik", "rupa", "tari", "teater",
                        "islam", "kristen", "katolik", "hindu", "buddha", "khonghucu", "kepercayaan", "kka"]

# 3. Pilihan bergambar: tiap pilihan boleh punya 'gambar'.
def tambah_gambar(pilihan):
    pilihan["items"]["properties"]["gambar"] = {
        "type": "string", "minLength": 1,
        "description": "Opsional. Apa yang tampak pada gambar pilihan ini (mis. \"3 perosotan berjajar\"). "
                       "Bila diisi, pilihan tampil sebagai gambar; 'label' tetap wajib dan dibacakan Kak Tata."}

varian = s["properties"]["latihan"]["properties"]["putaran"]["items"]["properties"]["slot"]["items"]["properties"]["varian"]["items"]["oneOf"]
for v in varian:
    if v["properties"]["jenis"].get("const") == "pilihan":
        tambah_gambar(v["properties"]["pilihan"])
tambah_gambar(s["properties"]["video"]["properties"]["checkpoint"]["items"]["properties"]["pilihan"])

# 4. Jenis soal baru: pasangkan (mencocokkan).
teks = {"type": "string", "minLength": 1}
varian.append({
    "type": "object",
    "description": "Anak memasangkan butir kiri dengan butir kanan. Belum ada di app; perlu dibuat tim pengembang.",
    "properties": {
        "id": {"type": "string", "pattern": ID, "description": "Id soal, unik di seluruh berkas."},
        "jenis": {"type": "string", "const": "pasangkan"},
        "tanya": dict(teks, description="Perintah, mis. \"Hitung. Lalu pasangkan dengan angkanya.\""),
        "pasangan": {
            "type": "array", "minItems": 2, "maxItems": 4,
            "description": "2–4 pasangan, ditulis SUDAH BERPASANGAN (kiri dengan kanan). App mengacak sisi kanan.",
            "items": {
                "type": "object", "additionalProperties": False, "required": ["kiri", "kanan"],
                "properties": {
                    "kiri": dict(teks, description="Teks butir kiri (dibacakan)."),
                    "gambarKiri": dict(teks, description="Opsional. Apa yang tampak pada gambar butir kiri."),
                    "kanan": dict(teks, description="Teks butir kanan (dibacakan)."),
                    "gambarKanan": dict(teks, description="Opsional. Apa yang tampak pada gambar butir kanan.")}}},
        "petunjuk": dict(teks, description="Diucapkan saat jawaban pertama belum tepat."),
        "alasan": dict(teks, description="Kenapa pasangannya begitu, untuk dibahas bersama.")},
    "required": ["id", "jenis", "tanya", "pasangan", "petunjuk", "alasan"],
    "additionalProperties": False})

(akar / "materi-bab.schema.json").write_text(json.dumps(s, ensure_ascii=False, indent=2) + "\n")
print("ditulis: skema/materi-bab.schema.json")
