[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/ibayhaqi/office-joke-off/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/ibayhaqi/office-joke-off/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off — entri kulkas ketat

Repo ini berisi entri untuk bounty make.fun **The One-Sentence
Office Joke-Off**: satu kalimat lelucon kehidupan kantor, di bawah
200 karakter, dinilai dari kelucuan, orisinalitas, dan kejelasan
dalam satu kali baca.

## Lelucon terhitung

> The office fridge has a cleaning rota, a sign-up sheet, and one container so old it has direct reports.

Ini revisi ketat dari entri awal: kata ganjal "now" dibuang
sehingga turn "direct reports" — wadah makanan yang diperlakukan
seperti manajer berbawahan — tiba lebih cepat. Alasan lengkapnya
ada di `docs/kandidat.md`, termasuk kandidat cadangan printer v2
yang tidak dikirim.

## Menjalankan

```bash
python3 main.py
```

Program memvalidasi lelucon (satu kalimat, di bawah 200 karakter,
memuat "fridge" dan "direct reports", tanpa kata ganjal "now",
dan sejumlah guard bentuk lain), lalu menulisnya ke
`output/entry.txt`. Direktori keluaran bisa diganti lewat
variabel lingkungan `MAKEFUN_OUTPUT_DIR`.

## Menguji

```bash
python3 -m unittest discover -s tests
```

Test memastikan lelucon final lolos validasi dan varian rusak —
versi lama dengan "now", huruf awal kecil, dua kalimat, teks
tanpa jangkar "fridge"/"direct reports", dan bentuk cacat lain —
semuanya ditolak.

## Struktur

- `main.py` — lelucon, validator, dan penulis file entry.
- `tests/test_main.py` — suite unittest untuk validator dan
  penulisan entry.
- `docs/kandidat.md` — rationale revisi dan kandidat cadangan.
- `docs/catatan.md` — catatan teknis bounty dan guard validasi.

Bounty ini gratis tanpa entry fee, berhadiah $2 untuk satu posisi
berbayar, dengan final pada Jumat, 11 Desember 2026 pukul 04:45
WIB.
