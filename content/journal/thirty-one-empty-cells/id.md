---
title: Permainan berakhir dengan 31 petak kosong
date: 2027-01-02
time: "12:53"
slug: thirty-one-empty-cells
lang: id
translation_of: ko
description: Dalam salah satu pengujian mode Tanpa Akhir, separuh papan masih kosong. Ada dua keping di baki, tetapi memasang keping satu petak sudah menjadi langkah terakhir.
category: design
copy_review: iris 2026-12-30
---

[Read in English →](/journal/thirty-one-empty-cells/)

Sekilas, permainan ini sepertinya masih bisa berlangsung lama. Baru 32 petak yang terisi di papan 8×8. Di baki tersisa dua keping, satu berukuran satu petak dan satu lagi berbentuk persegi 2×2. Berapa langkah lagi yang bisa kamu mainkan?

## Petak kosong bertemu di sudut

Kami menyusun papan ini untuk menguji kapan permainan dalam mode **Tanpa Akhir** berakhir. Mulai dari kiri atas, isi satu petak lalu lewati satu petak, begitu seterusnya. Di baris berikutnya, biarkan petak pertama kosong. Lanjutkan secara bergantian sampai delapan baris membentuk pola papan catur.

Pilih satu petak kosong. Lihat satu petak ke atas, bawah, kiri, atau kanan. Semua petak yang bersebelahan di keempat arah itu terisi. Untuk mencapai petak kosong lain dalam satu langkah, kamu harus bergerak serong.

## Petak kedua dari kiri

Dalam pengujian ini kami menaruh keping satu petak di petak kedua dari kiri pada baris teratas. Baris dan kolom tempat keping itu berada kini masing-masing berisi lima blok. Tak ada garis yang terhapus, jadi tak ada ruang baru yang terbuka.

Masih ada **31 petak kosong**. Keping persegi perlu dua petak kosong berdampingan dan dua lagi tepat di bawahnya. Sepasang petak pertama saja tak bisa ditemukan. Permainan berakhir di sini.

## Bagaimana kalau memilih petak lain?

Hasilnya tetap sama. Awalnya setiap baris dan setiap kolom hanya berisi empat blok. Menambah satu petak di mana pun tak akan membuat satu garis penuh. Ada 32 tempat yang bisa kamu pilih, tetapi hanya tersisa satu langkah.
