[English](#english) · [Türkçe](#turkce)

![3/4 görünüm](render_34.png)

![montaj kesitleri](render_montaj.png)

![parçalar](render_parcalar.png)

| ![ön yakın plan](render_detay_on.png) | ![yan yakın plan](render_detay_yan.png) |
|---|---|

<a id="english"></a>

# Nurol Makina Ejder Yalçın 4x4 – 1:36 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> **Warning:** This is an unofficial hobby model. It is not connected with Nurol Makina, SSB, MSB or any other organisation.
> Details were scaled by eye from public photos; it is not a technical reference.

A static display model showing only the exterior of the vehicle. It has not been printed or tried yet.

## Size (1:36)

| | Real | Model |
|---|---|---|
| Length | 5420 mm | 146 mm from bumper to rear wall; 158.2 with the spare wheel |
| Width | 2480 mm | fenders 69 mm, widest point 70.2 |
| Hull height | 2300 mm | roof 63.5 mm; 85.2 with weapon station and antenna |

Stand 173 x 86 mm.

## Parts

| STL | Part | Qty | Print orientation | Colour |
|---|---|---|---|---|
| `1_alt_sase` | lower hull, fenders, boxes, bumper | 1 | **upside down**, flat top face on the bed | sand, black |
| `2_ust_govde` | cab, hood, roof, mirrors | 1 | underside on the bed | sand, windows dark |
| `3_teker_5adet` | wheel (4 road wheels + spare) | **5** | outer face on the bed, pin up | tyre black, rim dark |
| `4_kule` | weapon station | 1 | base on the bed | sand |
| `5_namlu` | barrel | 1 | lying down | black |
| `6_kama` | D-section key between lower and upper hull | 1 | flat face on the bed | not visible |
| `7_stand` | stand | 1 | underside on the bed | anthracite, lettering white |

## Printing

0.4 mm nozzle, 0.12 mm layers, 3 walls, 15% infill, supports on only for `1_alt_sase`, `3_teker_5adet`, off for all other parts ([BASKI.md](BASKI.md)). Every part fits a 180 x 180 mm bed.

- Antennas are 1.5 mm, mirror arms 1.6 mm, handles 1.2 mm thick; take care when cleaning.
- The barrel is very small (16.8 x 2.2 x 1.8 mm), add a brim.
- The wheel's rim dish is on the bed side (1.6 mm). The 4 mm ring prints as a bridge supported by the 8 wheel nuts rising from the bed.
- `renksiz_STL` is for single-colour printing. Colours are in the `renkli_OBJ` and `renkli_GLB` files.

## Joints

Clearance is 0.13 mm on each side, mouths are chamfered.

| Joint | Pin | Insertion |
|---|---|---|
| Lower hull – upper hull | separate D key (8 mm diameter) | 4.2 mm in each half |
| Wheel – axle (4) | D, 4.8 mm, 1.15 mm off axis | 4.5 mm |
| Spare – rear wall | same as the wheel pin | 4.5 mm |
| Weapon station – roof | D, 6 mm | 4.5 mm |
| Barrel – weapon station | upright trapezoid section | 3.8 mm |

## Assembly order

1. Fit the D key into the lower hull and seat the upper hull on it. Both ends of the key are the same.
2. Fit the four wheels on the axles; the flat on the pin stays on top.
3. Fit the spare to the rear wall.
4. Seat the barrel in the weapon station, and the weapon station on the pin on the roof.
5. Seat the model in the wheel sockets on the stand (do not glue).

## Estimates and simplifications

- No top-down photo was found: the positions of roof hatches, the box, lamps and rails are guesses.
- No straight rear photo was found: the rear door, window, lamps, towing hardware and the rightward offset of the spare are guesses.
- Side and front proportions were taken mostly from photos of the Gidran (based on Ejder Yalçın) in the Hungarian army.
- The wire mesh over the windscreen was left off so the glass can be seen. The chain is in blocks, and the grille slats are thicker than real.
- The weapon station was modelled simplified, as a general outer shape. It is equipment that varies between vehicles.
- The underside and suspension are simplified. There is no lettering, flag or logo on the vehicle.

## Files and regenerating

```
python ejder_yalcin.py
blender --background --factory-startup --python ejder_yalcin_blender.py -- .
```

`ortak.py` holds the joint, lettering, stand and export helpers (manifold3d, numpy, fontTools, Arial Bold).

## Sources

Used for reference only, not in the folder.

- [Nurol Makina: Ejder Yalçın 4x4](https://www.nurolmakina.com.tr/en/products/ejder-yalcin-4x4): product page and gallery
- [Wikipedia: Nurol Ejder](https://en.wikipedia.org/wiki/Nurol_Ejder): rounded length 5.4 m, width 2.5 m, height 2.3 m
- Summary in search results: 5.42 x 2.48 x 2.30 m (Army Recognition etc.; the page was not opened to verify)
- [Commons: Nurol Ejder 4×4](https://commons.wikimedia.org/wiki/Category:Nurol_Ejder_4%C3%974): side, front and 3/4 photos

## Credits

Made by [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) and [Slimoo-Official](https://github.com/Slimoo-Official).

## License

Code is MIT (`LICENSE`), models and images are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# Nurol Makina Ejder Yalçın 4x4 – 1:36 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> **Uyarı:** Resmi olmayan bir hobi maketidir. Nurol Makina, SSB, MSB veya başka bir kurumla bağlantısı yoktur.
> Ayrıntılar kamuya açık fotoğraflardan göz kararı oranlanmıştır; teknik referans değildir.

Aracın yalnız dış görünüşünü gösteren durağan sergi maketi. Henüz basılıp denenmedi.

## Ölçüler (1:36)

| | Gerçek | Maket |
|---|---|---|
| Boy | 5420 mm | tampondan arka duvara 146 mm; stepne ile 158,2 |
| En | 2480 mm | çamurluklar 69 mm, en geniş yer 70,2 |
| Gövde yüksekliği | 2300 mm | tavan 63,5 mm; silah istasyonu ve antenle 85,2 |

Stand 173 x 86 mm.

## Parçalar

| STL | Parça | Adet | Baskı yönü | Renk |
|---|---|---|---|---|
| `1_alt_sase` | alt gövde, çamurluklar, sandıklar, tampon | 1 | **ters**, üst düz yüzü tablada | kum, siyah |
| `2_ust_govde` | kabin, kaput, tavan, aynalar | 1 | alt yüzü tablada | kum, camlar koyu |
| `3_teker_5adet` | teker (4 yol tekeri + stepne) | **5** | dış yüzü tablada, pim yukarı | lastik siyah, jant koyu |
| `4_kule` | silah istasyonu | 1 | tabanı tablada | kum |
| `5_namlu` | namlu | 1 | yatık | siyah |
| `6_kama` | alt ve üst gövde arasındaki D kesitli kama | 1 | düz yüzü tablada | görünmez |
| `7_stand` | stand | 1 | alt yüzü tablada | antrasit, yazı beyaz |

## Baskı

0,4 mm uç, 0,12 mm katman, 3 duvar, %15 dolgu, destek yalnız `1_alt_sase`, `3_teker_5adet` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)). Her parça 180 x 180 mm tablaya sığar.

- Antenler 1,5 mm, ayna kolları 1,6 mm, tutamaklar 1,2 mm kalınlıktadır; temizlerken dikkat.
- Namlu çok küçüktür (16,8 x 2,2 x 1,8 mm), kenarlık ekleyin.
- Tekerin jant çanağı tabla tarafındadır (1,6 mm). 4 mm'lik halka, tabladan çıkan 8 bijonun desteğiyle köprü olarak basılır.
- `renksiz_STL` tek renk baskı içindir. Renkler `renkli_OBJ` ve `renkli_GLB` dosyalarındadır.

## Geçmeler

Her yanda boşluk 0,13 mm, ağızlar pahlı.

| Birleşme | Pim | Giriş |
|---|---|---|
| Alt gövde – üst gövde | ayrı D kama (8 mm çap) | her yarıda 4,2 mm |
| Teker – dingil (4) | D, 4,8 mm, eksenden 1,15 mm kaçık | 4,5 mm |
| Stepne – arka duvar | teker pimiyle aynı | 4,5 mm |
| Kule – tavan | D, 6 mm | 4,5 mm |
| Namlu – kule | dik yamuk kesit | 3,8 mm |

## Montaj sırası

1. D kamayı alt gövdeye takın, üst gövdeyi üstüne oturtun. Kamanın iki ucu aynıdır.
2. Dört tekeri dingillere takın, pimdeki düzlük üstte kalır.
3. Stepneyi arka duvara takın.
4. Namluyu kuleye, kuleyi tavandaki pime oturtun.
5. Maketi standdaki teker yuvalarına oturtun (yapıştırmayın).

## Tahminler ve sadeleştirmeler

- Üstten fotoğraf bulunamadı: tavan kapakları, kutu, lambalar ve rayların yeri tahmindir.
- Düz arkadan fotoğraf bulunamadı: arka kapı, pencere, lambalar, çeki donanımı ve stepnenin sağa kaçıklığı tahmindir.
- Yan ve ön oranlar ağırlıkla Macar ordusundaki Gidran (Ejder Yalçın temelli) fotoğraflarından alındı.
- Ön cam tel kafesi cam görünsün diye konmadı. Zincir bloklar halinde, ızgara çıtaları gerçeğinden kalındır.
- Silah istasyonu genel dış biçimiyle, sadeleştirilmiş modellendi. Araca göre değişen bir donanımdır.
- Alt yüz ve süspansiyon sadeleştirildi. Araç üstünde yazı, bayrak ve logo yoktur.

## Dosyalar ve yeniden üretme

```
python ejder_yalcin.py
blender --background --factory-startup --python ejder_yalcin_blender.py -- .
```

`ortak.py` geçme, yazı, stand ve dışa aktarma yardımcılarıdır (manifold3d, numpy, fontTools, Arial Bold).

## Kaynaklar

Yalnız bakmak için kullanıldı, klasörde yoktur.

- [Nurol Makina: Ejder Yalçın 4x4](https://www.nurolmakina.com.tr/en/products/ejder-yalcin-4x4): ürün sayfası ve galeri
- [Wikipedia: Nurol Ejder](https://en.wikipedia.org/wiki/Nurol_Ejder): yuvarlatılmış boy 5,4 m, en 2,5 m, yükseklik 2,3 m
- Arama sonuçlarındaki özet: 5,42 x 2,48 x 2,30 m (Army Recognition vb.; sayfa açılıp doğrulanmadı)
- [Commons: Nurol Ejder 4×4](https://commons.wikimedia.org/wiki/Category:Nurol_Ejder_4%C3%974): yan, ön ve 3/4 fotoğraflar

## Emeği geçenler

Yapanlar: [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) ve [Slimoo-Official](https://github.com/Slimoo-Official).

## Lisans

Kod MIT (`LICENSE`), modeller ve görseller CC BY 4.0 (`LICENSE-MODELS`).
