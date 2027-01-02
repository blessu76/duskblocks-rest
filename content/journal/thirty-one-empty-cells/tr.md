---
title: 31 boş kare varken oyun bitti
date: 2027-01-02
time: "12:53"
slug: thirty-one-empty-cells
lang: tr
translation_of: ko
description: Sonsuz modu için hazırladığımız bir testte tahtanın yarısı boş. Tepside iki parça var ama tek karelik parçayı koyduğun anda oyun bitiyor.
category: design
copy_review: iris 2026-12-30
---

[Read in English →](/journal/thirty-one-empty-cells/)

İlk bakışta oyun daha epey sürecek gibi görünüyor. 8×8’lik tahtanın yalnızca 32 karesi dolu. Tepside tek karelik bir parçayla 2×2’lik bir kare kaldı. Sence kaç hamle daha yapabilirsin?

## Boş kareler köşelerinden buluşuyor

Bu tahtayı **Sonsuz** modunda oyunun ne zaman bittiğini sınamak için hazırladık. Sol üst köşeden başlayıp bir kareye blok koy, bir kareyi boş bırak. Sonraki satıra boş bir kareyle başla. Sekiz satır boyunca böyle devam edince bir satranç tahtası deseni oluşuyor.

Boş bir kare seç. Bir kare yukarı, aşağı, sağa ve sola bak. Tahtada bu yönlerdeki komşu karelerin hepsi dolu. Başka bir boş kareye tek adımda gitmek için çapraz ilerlemen gerekiyor.

## Soldan ikinci kare

Testte tek karelik parçayı en üst satırda soldan ikinci kareye koyuyoruz. Artık hem o satırda hem de o sütunda beşer blok var. Hiçbir çizgi silinmediği için yeni yer açılmıyor.

Hâlâ **31 boş kare** var. Kalan parçaya yan yana iki boş kare ve tam altlarında iki boş kare daha gerekiyor. İlk ikisini bile bulamıyorsun. Oyun burada bitiyor.

## Başka bir boş kare seçseydin?

Sonuç değişmezdi. Başlangıçta her satırda ve her sütunda yalnızca dört blok vardı. Nereye koyarsan koy, tek kareyle bir çizgiyi tamamlayamazsın. Seçebileceğin 32 yer vardı ama yalnızca bir hamlen kalmıştı.
