# Catatan desain

- Program deterministik, pustaka standar saja, tanpa jaringan.
- Lelucon divalidasi sebelum ditulis: satu baris, tepat satu kalimat,
  di bawah 200 karakter (gerbang scorer menerima 1–199 karakter),
  huruf awal kapital, wajib memuat premis "fridge" dan belokan
  "direct reports", dan varian berpadded " now " ditolak (revisi
  kulkas ketat 2026-12-09, disetujui Imam: versi tanpa "now"
  menggantikan entri terhitung sebelumnya demi ekonomi kata).
- Output ganda: dicetak ke stdout dan ditulis ke `entry.txt` di
  `MAKEFUN_OUTPUT_DIR` dengan mode 0644, sesuai protokol scorer kit.
- Lelucon final memakai eskalasi tiga langkah yang berakhir pada
  belokan "direct reports" — premis kulkas kantor yang familiar,
  punchline yang tidak klise.
- Kandidat lain dan alasan pemilihannya ada di `docs/kandidat.md`.

Jalankan: `python3 main.py` — Tes: `python3 -m unittest discover -s tests`
