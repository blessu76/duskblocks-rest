---
title: Saat 380 milidetik menjadi nol
date: 2026-12-26
time: "16:37"
slug: when-380-milliseconds-become-zero
lang: id
translation_of: ko
description: Kartu hasil di Dusk Blocks membesar sambil perlahan terlihat. Pengaturan perangkat bisa membuat durasi animasi singkat itu menjadi nol.
category: design
copy_review: iris 2026-12-20
---

[Read in English →](/journal/when-380-milliseconds-become-zero/)

Saat permainan berakhir, perhatikan tepi kartu hasil. Tepinya bergerak ke luar ketika kartu makin jelas. Awalnya kartu transparan dan ukurannya 90% dari ukuran akhir.

## Satu kartu, dua durasi

Biasanya animasi berlangsung selama 380 milidetik, sedikit kurang dari 0,4 detik. Ketika perangkat meminta aplikasi mengurangi gerakan, game mengatur durasinya menjadi nol. Kartu langsung muncul dalam ukuran penuh dan tidak lagi transparan. Hasilnya bisa segera dibaca.

## Saat bermain

Papan menerima permintaan yang sama. Biasanya ada efek visual di atas petak yang baru kosong saat kamu menghapus satu baris. Jika gerakan dikurangi, game melewati efek itu. Kalau permintaan datang saat efek sedang berlangsung, game menghentikannya.

Coba lihat papan sesaat setelah satu baris terhapus. Cari ruang yang ditinggalkan baris tadi. Kamu tetap bisa memakainya untuk merencanakan langkah berikutnya.

## Sebelum langkah pertama

Saat gerakan dikurangi, animasi pembuka dilewati. Di layar utama, latar belakang di balik tombol berhenti bergerak. Kamu bisa melihat bedanya sebelum memilih papan.

## Bagaimana dengan suara?

Buka **Pengaturan**. **Efek suara** dan **Getaran** punya sakelar masing-masing. Kamu bisa tetap mendengar suara baris yang terhapus sambil menghilangkan gerakan kartu hasil.
