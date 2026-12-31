---
title: On beş kare silinince neden iki çizgi sayılıyor?
date: 2026-12-31
time: "13:23"
slug: fifteen-cells-two-lines
lang: tr
translation_of: ko
description: En üst satırla en soldaki sütun bir köşeyi paylaşır. Oyunu sınadığımız bir tahtada tek karelik parçanın nasıl 401 puan getirdiğine bakalım.
category: design
copy_review: iris 2026-12-30
---

[Read in English →](/journal/fifteen-cells-two-lines/)

Kâğıda 8×8 karelik bir oyun tahtası çiz. Sol üst köşeyi boş bırak. Köşenin sağındaki yedi kareyle altındaki yedi kareyi aynı renge boya. Diğer kareler boş kalsın. İki çizgi aynı anda dolduğunda ne olduğunu bu düzenle sınarız.

## İki kez sayılan köşe

Köşeye aynı renkte, tek karelik bir parça koy. Parmağınla en üst satırı soldan sağa say. Sekiz kare. Köşeye dönüp aşağı doğru sayınca yine sekiz kare ediyor. Parmağın az önce koyduğun parçaya iki kez değdi.

Oyun, kareleri silmeden önce dolan bütün satır ve sütunları bulur. Önce satırı silip sonra sütuna baksaydı sütunda bir kare eksik çıkardı. İkisi birlikte silinince **15 kare** boşalır.

## Tek kareyle 401 puan

Bu hamleden önce kombo sayacının sıfırda olduğunu düşün. Parçayı koyduğun için 1, iki çizgiyi aynı anda sildiğin için 40 puan alırsın. İki çizgi de tek renk olduğu için her biri 30 puan daha getirir. Buraya kadar 101 puan.

Kâğıda bir daha bak. Boyalı tek kare kalmadı. Tahtayı tamamen boşaltmak 300 puan daha kazandırır. Böylece tek hamlede **401 puan** alırsın.

## Bir kare daha boyarsan

İlk çizime dön ve bu kez sağ alt köşeyi de boya. Aynı parçayı sol üst köşeye koy. Yine aynı iki çizgi silinir. Bu kez sağ altta boyalı bir kare kaldığı için hamlenin değeri 101 puanda kalır.
