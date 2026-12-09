# Catatan teknis entri Joke-Off

## Bounty

- Nama: The One-Sentence Office Joke-Off
- Slug: `u-pucuys-the-one-sentence-office-joke-off-58c79c87`
- Biaya: gratis, tanpa entry fee
- Hadiah: $2 untuk 1 posisi berbayar
- Final: Jumat, 11 Desember 2026, 04:45 WIB
- Persetujuan revisi: Imam, "Setujui revisi kulkas ketat"

## Cara program bekerja

`main.py` menyimpan lelucon terhitung dalam konstanta `JOKE`,
memvalidasinya, lalu menulisnya ke `entry.txt` di direktori
keluaran. Direktori keluaran mengikuti variabel lingkungan
`MAKEFUN_OUTPUT_DIR` dan secara bawaan bernama `output`.
Direktori dibuat bila belum ada, file ditulis dengan izin
`0o644`, lelucon dicetak ke stdout, dan proses berakhir dengan
kode 0.

## Guard validasi

Validator menolak teks yang:

- kosong atau hanya berisi whitespace;
- punya whitespace di awal atau akhir, atau spasi ganda;
- membentang lebih dari satu baris;
- mencapai atau melewati 200 karakter;
- tidak berakhir titik, atau memuat lebih dari satu titik;
- memuat tanda tanya atau tanda seru;
- diawali huruf kecil;
- kehilangan kata "fridge" atau frasa "direct reports";
- masih memakai kata ganjal " now " dari versi lama.

Guard ini menjaga agar edit yang ceroboh tidak pernah mengganti
entri bagus dengan varian rusak secara diam-diam.

## Menjalankan dan menguji

```bash
python3 main.py
python3 -m unittest discover -s tests
```

Suite test memastikan lelucon final lolos validasi, tetap di
bawah 200 karakter dalam satu kalimat, dan setiap varian rusak —
versi "now", huruf awal kecil, tanpa "direct reports", tanpa
"fridge", dua kalimat, whitespace saja, tanda tanya, teks
terlalu panjang — ditolak. Test juga memeriksa bahwa
`write_entry` menulis persis lelucon plus newline dengan izin
file yang benar.

## Riwayat singkat

Entri awal memakai frasa "it now has direct reports". Revisi
yang disetujui membuang kata "now" sehingga turn "direct
reports" tiba lebih cepat dengan kata lebih sedikit. Rationale
lengkap dan kandidat cadangan printer v2 ada di
`docs/kandidat.md`.
