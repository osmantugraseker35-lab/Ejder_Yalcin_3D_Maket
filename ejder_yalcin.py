"""Nurol Makina EJDER YALCIN 4x4 - 1:36 basilabilir sergi maketi (yalniz dis gorunus).
Boy 5420, en 2480, govde yuksekligi 2300 mm. Ayrinti yerleri yan/on fotograflardan oranlama.
Koordinatlar mm. X: arkadan buruna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import os, sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType
from ortak import *

ZU = 40.0                       # ust govde / alt sase ayrimi
ZR = 63.5                       # tavan
XR = 4.0                        # arka yuz
HW = 28.0                       # govde yari genisligi (alt)
TW = 17.0                       # teker arasindaki tekne yari genisligi
AKS = (26.0, 107.0)
WR, WZ, WIN, WOUT = 14.6, 14.6, 22.2, 34.2
GEN = WOUT - WIN
SY, SZ = -9.0, 47.0             # stepne merkezi
SIN = XR - 0.15                 # stepnenin ic yuzu (x)
KX, KY = 73.0, 0.0              # kule


def daire(u, v, r, n=64):
    return CrossSection.circle(r, n).translate([u, v])


def cerceve(c, w):
    return c.offset(w, JT) - c


def yuz_y(z):
    """Yan duvarin yari genisligi: z=48 ustunde iceri yatik."""
    return HW - max(0.0, z - 48.0) * 3.6 / 15.5


EG = 3.6 / 15.5


def egik(c, s, d0, d1):
    """XZ kesiti yatik ust duvara (z>48): d = duvardan disa."""
    return c.extrude(d1 - d0).translate([0, 0, d0]).transform(
        [[1, 0, 0, 0], [0, -s * EG, s, s * (HW + 48 * EG)], [0, 1, 0, 0]])


def duz(c, s, d0, d1, y=HW):
    return c_xz(c, s * (y + d0), s * (y + d1))


def kab(x0, x1, z0, z1, s, h=0.6, y=HW, yon=1):
    """Yan duvara kabartma. yon=+1: alt yuzu 45 derece (dik basilan), -1: ust yuzu (ters basilan)."""
    d = box(x0, x1, s * (y - 0.4), s * y, z0 - h * (yon > 0), z1 + h * (yon < 0))
    return hull(d, box(x0, x1, s * (y - 0.4), s * (y + h), z0, z1))


def kabe(x0, x1, z0, z1, s, h=0.6):
    """Yatik duvara kabartma."""
    y0, y1 = yuz_y(z0 - h), yuz_y(z1)
    a = box(x0, x1, s * (y0 - 0.9), s * y0, z0 - h, z0 - h + 0.05)
    b = box(x0, x1, s * (yuz_y(z0) - 0.9), s * (yuz_y(z0) + h), z0, z0 + 0.05)
    c = box(x0, x1, s * (y1 - 0.9), s * (y1 + h), z1 - 0.05, z1)
    return hull(a, b, c)


def on(y0, y1, z0, z1, x, h=0.6, yon=1, derin=1.0):
    d = box(x - derin, x, y0, y1, z0 - h * (yon > 0), z1 + h * (yon < 0))
    return hull(d, box(x - 0.1, x + h, y0, y1, z0, z1))


def arka(y0, y1, z0, z1, h=0.6, yon=1, x=XR):
    d = box(x, x + 0.5, y0, y1, z0 - h * (yon > 0), z1 + h * (yon < 0))
    return hull(d, box(x - h, x + 0.1, y0, y1, z0, z1))


def civata_y(x, z, s, y=HW, r=0.5):
    return Manifold.cylinder(0.75, r, r * 0.8, 12).rotate([-90 * s, 0, 0]).translate([x, s * (y - 0.3), z])


def civata_e(x, z, s, r=0.5):
    return civata_y(x, z, s, yuz_y(z), r)


def civata_x(y, z, x=XR, r=0.5):
    return Manifold.cylinder(0.75, r, r * 0.8, 12).rotate([0, -90, 0]).translate([x + 0.3, y, z])


def cubuk(noktalar, r=0.55):
    return union(hull(Manifold.sphere(r, 12).translate(list(a)), Manifold.sphere(r, 12).translate(list(b)))
                 for a, b in zip(noktalar, noktalar[1:]))


# ------------------------------------------------------------ teker (yerel: merkez eksende, dis yuz y = +gen)
def teker_yap():
    lastik = daire(0, 0, WR, 96)
    govde = c_xz(lastik, 0, GEN - 1.0) + hull(c_xz(lastik, GEN - 1.01, GEN - 1.0), c_xz(lastik.offset(-1.0, JT), GEN - 0.01, GEN))
    govde = govde ^ hull(c_xz(lastik.offset(-0.8, JT), 0, 0.01), c_xz(lastik, 0.8, GEN))
    for k in range(20):                                   # iri, capraz sirali dis bloklari
        a = 18.0 * k
        for y0, y1, da in ((-1, GEN * 0.36, 0.0), (GEN * 0.36, GEN * 0.66, 6.0), (GEN * 0.66, GEN + 1, 12.0)):
            govde -= box(WR - 1.3, WR + 1, y0, y1, -0.7, 0.7).rotate([0, a + da, 0])
    for y in (GEN * 0.36, GEN * 0.66):
        govde -= c_xz(daire(0, 0, WR + 1) - daire(0, 0, WR - 0.7), y - 0.3, y + 0.3)
    canak = daire(0, 0, 8.4) - daire(0, 0, 4.4)           # jant canagi
    govde -= c_xz(daire(0, 0, 10.1) - daire(0, 0, 9.2), GEN - 0.9, GEN + 1)     # jant kenar halkasi
    for k in range(8):                                    # bijonlar: tabladan baslar, havada kalmaz
        a = 2 * np.pi * (k + 0.5) / 8
        canak -= daire(6.4 * np.cos(a), 6.4 * np.sin(a), 0.7, 24)
    govde -= c_xz(canak, GEN - 1.6, GEN + 1)
    for k in range(6):                                    # gobek civatalari
        a = 2 * np.pi * k / 6
        govde -= c_xz(daire(3.2 * np.cos(a), 3.2 * np.sin(a), 0.55, 16), GEN - 0.6, GEN + 1)
    govde -= c_xz(daire(0, 0, 2.2) - daire(0, 0, 1.5), GEN - 0.6, GEN + 1)
    taban = govde ^ c_xz(daire(0, 0, 8.4) - daire(0, 0, 4.4), GEN - 2.2, GEN - 1.55)
    jant = (govde ^ c_xz(daire(0, 0, 9.2), GEN - 2.2, GEN + 1)) - taban
    return govde, jant, taban


TEKER, JANT, TABAN = teker_yap()
D_TEK = d_sect(2.4, 1.55)
PIN_DX = 1.15            # pim eksenden kacik


def teker_koy(x, z, s, yic):
    """Ic yuzu |y| = yic olan teker. Sag teker ayni parcanin 180 derece donmusu."""
    pim = peg(D_TEK, 4.65).rotate([90, 0, 0]).translate([-PIN_DX, 0, 0])
    g, j, t = TEKER, JANT, TABAN
    if s < 0:
        pim, g, j, t = (m.rotate([0, 0, 180]) for m in (pim, g, j, t))
    pim, g, j, t = (m.translate([x, s * yic, z]) for m in (pim, g, j, t))
    return g + pim, {"lastik": g - j - t, "jant": j, "koyu": (pim - g) + t}, pim


def teker_yuva(x, z, s, yuz, pah=0.25):
    m = socket(D_TEK, 4.9, pah).rotate([90, 0, 0]).translate([x, yuz, z])
    return m if s > 0 else m.mirror([0, 1, 0])


J = []

# ------------------------------------------------------------ UST GOVDE
XW0, XW1 = 96.0, 83.5           # on cam dibi / ust kenari
ZW0 = 51.0
kabin = xz([[XR, ZU], [XW0, ZU], [XW0, ZW0], [XW1, ZR], [8.0, ZR], [XR, 60.5]], -30, 30)
kabin ^= c_yz(cs([(-HW, ZU - 1), (HW, ZU - 1), (HW, 48), (HW - 3.6, ZR), (-(HW - 3.6), ZR), (-HW, 48)]), 0, 120)
kaput = xz([[XW0 - 0.5, ZU], [140.0, ZU], [140.0, 45.0], [138.0, 46.6], [XW0 - 0.5, 51.0]], -30, 30)
kaput ^= xy([[90, -25.5], [134, -25.5], [140, -21], [140, 21], [134, 25.5], [90, 25.5]], 0, 80)
kaput ^= c_yz(cs([(-25.5, ZU - 1), (25.5, ZU - 1), (25.5, 44.5), (20.0, 52), (-20.0, 52), (-25.5, 44.5)]), 80, 160)
ust = kabin + kaput

ek, oyuk, sonra, cam, koyu, krem, kirmizi = [], [], [], [], [], [], []

# on camlar: iki parca, kalin cerceve, gomuk cam
_L = float(np.hypot(XW0 - XW1, ZR - ZW0))
_cx, _cz = (XW0 - XW1) / _L, (ZR - ZW0) / _L


def cam_on(c, d0, d1):
    """Egik on cam: u = y, v = yuzey boyunca yukari, d = disa."""
    return c.extrude(d1 - d0).translate([0, 0, d0]).transform(
        [[0, -_cx, _cz, XW0], [1, 0, 0, 0], [0, _cz, _cx, ZW0]])


for a, b in ((-22.0, -1.4), (1.4, 22.0)):
    dis = 1 if a > 0 else -1
    p = cs([(a, 4.0), (b, 4.0), (b - 2.2 * (dis > 0), 14.6), (a + 2.2 * (dis < 0), 14.6)])
    ek.append(cam_on(cerceve(p, 1.1), -0.3, 0.7))
    oyuk.append(cam_on(p, -0.7, 1.6))
    cam.append(cam_on(p, -1.3, -0.7))
    for u, v in ((a + 2.5, 2.9), ((a + b) / 2, 2.9), (b - 2.5, 2.9)):
        ek.append(cam_on(daire(u, v, 0.5, 12), -0.2, 1.0))
    sil = cam_on(rect((a + b) / 2 - 0.3, 3.0, (a + b) / 2 + 0.3, 9.5).rotate(0), -0.7, -0.2)     # silecek
    sonra.append(sil)
    koyu.append(sil)

# yan camlar ve kapilar
KAPILAR = ((41.5, 60.0), (64.0, 83.0))
for s in (1, -1):
    kapi_cam = [cs([(46.0, 50.6), (56.0, 50.6), (56.0, 57.4), (46.0, 57.4)]),
                cs([(68.5, 50.6), (80.5, 50.6), (77.5, 57.6), (68.5, 57.6)]),
                cs([(32.0, 54.0), (36.2, 54.0), (36.2, 58.0), (32.0, 58.0)])]
    for p in kapi_cam:
        b = p.bounds()
        ek.append(egik(cerceve(p, 1.0), s, -0.3, 0.55))   # cerceve 0.55 kabarik
        oyuk.append(egik(p, s, -0.5, 1.5))
        cam.append(egik(p, s, -1.1, -0.5))
        koyu.append(egik(cerceve(p, 0.45), s, -0.6, 0.6))
        for x in (b[0] - 0.5, b[2] + 0.5):
            for z in (b[1] - 0.5, b[3] + 0.5):
                if not (x > 78 and z > 55):
                    ek.append(civata_e(x, z + 0.0, s, 0.55))
    for x0, x1 in KAPILAR:
        kap = rect(x0, ZU - 3, x1, 60.6)
        cv = cerceve(kap, 0.5)
        oyuk.append(duz(cv ^ rect(0, ZU, 200, 48.0), s, -0.45, 1))
        oyuk.append(egik(cv ^ rect(0, 48.0, 200, 70), s, -0.45, 1))
        for z in (42.5, 53.0):                                   # menteseler (kapinin on kenari)
            f = kab if z < 46 else None
            ek.append(kab(x1 - 1.2, x1 + 1.6, z, z + 2.2, s) if f else kabe(x1 - 1.2, x1 + 1.6, z, z + 2.2, s))
        ek.append(kab(x0 + 2.0, x0 + 6.0, 44.6, 45.6, s, 0.8))       # kol
        koyu.append(kab(x0 + 2.0, x0 + 6.0, 44.6, 45.6, s, 0.8))
        # atis mazgali kapagi (damla bicimli)
        xm = (x0 + x1) / 2
        d = hull(kab(xm - 1.6, xm - 0.4, 42.6, 45.4, s), kab(xm + 0.8, xm + 1.8, 43.4, 44.6, s))
        ek.append(d)
        ek.append(civata_y(xm - 1.0, 44.0, s, HW + 0.5, 0.45))
    # tutamak borulari
    for x, z0, z1 in ((38.8, 42.0, 55.0), (62.0, 42.0, 56.0), (85.5, 41.6, 50.0)):
        y0, y1 = yuz_y(z0) + 0.9, yuz_y(z1) + 0.9
        t = cubuk([(x, s * (y0 - 1.4), z0), (x, s * y0, z0 + 1.2), (x, s * y1, z1), (x, s * (y1 - 1.4), z1 + 1.0)], 0.6)
        ek.append(t)
        koyu.append(t)
    # kemer cizgisi civatalari
    for x in np.arange(9.0, 92.0, 4.6):
        if not any(a - 1.5 < x < a + 1.5 for a, _ in KAPILAR) and not any(b - 1.5 < x < b + 1.8 for _, b in KAPILAR):
            ek.append(civata_y(float(x), 41.4, s))
    for x in np.arange(10.0, 80.0, 5.2):
        ek.append(civata_e(float(x), 61.3, s, 0.45))
    # on yan: kaput havalandirmasi ve sinyal
    pnl = duz(rect(120.0, 41.6, 133.0, 45.6), s, -0.6, 0.5, 25.5)
    ek.append(pnl)
    for x in np.arange(121.2, 132.0, 1.7):
        oyuk.append(duz(rect(x, 42.2, x + 0.8, 45.0), s, -0.3, 1.5, 25.5))
    koyu.append(pnl)
    sny = kab(98.0, 100.4, 42.8, 44.6, s, 0.7, 25.5)
    ek.append(sny)
    krem.append(sny)
    for x in (102.0, 108.0, 114.0):
        ek.append(civata_y(x, 42.0, s, 25.5))

# arka yan: esya rafi ve rulolar
for s in (1, -1):
    for x in (7.0, 12.0, 17.0, 22.0, 27.0):
        ek.append(kabe(x, x + 1.1, 50.0, 59.4, s, 0.8))
        koyu.append(kabe(x, x + 1.1, 50.0, 59.4, s, 0.8))
    for z in (52.0, 57.0):
        b = egik(rect(6.4, z, 29.0, z + 0.9), s, -0.3, 0.95)
        ek.append(b)
        koyu.append(b)
    for x0, x1, r in ((6.0, 17.0, 1.9), (17.6, 29.5, 2.1)):
        rulo = cylx(x0, x1, s * (HW + 0.3), 45.4, r, 32)
        rulo += hull(box(x0, x1, s * (HW - 0.4), s * HW, 45.4 - r - 1.8, 45.4),
                     cylx(x0, x1, s * (HW + 0.3), 45.4, r, 32))
        for x in (x0 + 2.0, x1 - 2.6):
            rulo -= cylx(x, x + 0.6, s * (HW + 0.3), 45.4, r + 1, 32) - cylx(x, x + 0.6, s * (HW + 0.3), 45.4, r - 0.45, 32)
        ek.append(rulo)
        koyu.append(rulo)

# arka yuz: kapi, lamba, kutular
kp = rect(-1.0, ZU - 5, 19.0, 59.0)
oyuk.append(c_yz(cerceve(kp, 0.55), XR - 1.5, XR + 0.5))
for z in (43.0, 54.0):
    ek.append(arka(18.4, 21.4, z, z + 2.0, 0.7))
kl = arka(8.0, 12.0, 46.0, 47.2, 0.9)
ek.append(kl)
koyu.append(kl)
cm = arka(5.0, 14.0, 51.5, 57.0, 0.55)
ek.append(cm)
oyuk.append(c_yz(rect(6.0, 52.4, 13.0, 56.0), XR - 2, XR - 0.1))
cam.append(c_yz(rect(6.0, 52.4, 13.0, 56.0), XR - 0.1, XR + 0.0) + c_yz(rect(6.0, 52.4, 13.0, 56.0), XR, XR + 0.4))
for s in (1, -1):
    l = arka(s * 24.0 - 1.3, s * 24.0 + 1.3, 55.0, 58.0, 0.8)
    ek.append(l)
    kirmizi.append(l)
for y in np.arange(-24.0, 25.0, 6.0):
    if abs(y - SY) > 8:
        ek.append(civata_x(float(y), 61.0))

# tavan
T = ZR


def tb(x0, x1, y0, y1, h, z0=T - 0.3):
    return box(x0, x1, y0, y1, z0, T + h)


ek.append(cylz(KX, KY, T - 0.3, T + 1.2, 10.5, seg=96))                        # kule kaidesi
for y in (-10.0, 10.0):                                                       # arka kapaklar
    k = CrossSection.square([17.0, 13.0], True).offset(-1.8, JT).offset(1.8, JoinType.Round, 2.0, 32)
    kpk = k.extrude(1.5).translate([47.0, y, T - 0.3])
    ek.append(kpk)
    oyuk.append((k.offset(-1.2, JT) - k.offset(-1.7, JT)).extrude(1).translate([47.0, y, T + 0.8]))
    ek.append(tb(38.2, 40.6, y - 4.0, y + 4.0, 1.8))
    ek.append(tb(52.0, 53.2, y - 2.0, y + 2.0, 2.1))
# arka sol/sag: sis havanlari
for s in (1, -1):
    ek.append(tb(12.0, 28.0, s * 13.0, s * 22.0, 2.0))
    for x in (14.0, 18.4, 22.8, 27.0):
        t = Manifold.cylinder(4.6, 1.3, 1.3, 24).rotate([-30 * s, 0, 0]).translate([x, s * 18.0, T + 1.0])
        t -= Manifold.cylinder(2.0, 0.6, 0.6, 16).translate([0, 0, 3.0]).rotate([-30 * s, 0, 0]).translate([x, s * 18.0, T + 1.0])
        ek.append(t)
        koyu.append(t)
# havalandirma kutusu
kutu = tb(8.0, 22.0, -9.0, 9.0, 3.0)
for x in np.arange(9.8, 20.0, 2.1):
    kutu -= box(x, x + 0.9, -7.5, 7.5, T + 2.3, T + 5)
ek.append(kutu)
# egzoz / hava bacasi (sag)
baca = cylz(44.0, -20.0, T - 0.3, T + 12.0, 1.4, seg=32) - cylz(44.0, -20.0, T + 10.5, T + 13, 0.7, seg=16)
baca += cylz(44.0, -20.0, T - 0.3, T + 1.4, 2.2, seg=32)
ek.append(baca)
koyu.append(baca)
# ray: tavan kenari
for s in (1, -1):
    r = xz([[31.0, T - 0.3], [61.5, T - 0.3], [60.0, T + 1.8], [32.5, T + 1.8]], s * 22.0, s * 23.2)
    for x in np.arange(35.0, 57.0, 5.2):
        r -= box(x, x + 1.4, -40, 40, T + 0.2, T + 1.0)
    ek.append(r)
    # kaldirma halkalari
    for x in (7.5, 79.0):
        h = xz([[x, T - 0.3], [x + 3.6, T - 0.3], [x + 2.8, T + 2.8], [x + 0.8, T + 2.8]], s * 21.4, s * 22.8)
        h -= cylz(0, 0, 0, 0.1, 0.1) + box(x + 1.2, x + 2.4, -40, 40, T + 0.8, T + 1.8)
        ek.append(h)
# on kose lambalari ve kafesli projektor
for y in (-19.0, -13.0, 13.0, 19.0):
    l = tb(79.0, 82.6, y - 1.8, y + 1.8, 1.6)
    ek.append(l)
    (kirmizi if abs(y) < 15 else koyu).append(l)
pr = hull(tb(70.0, 74.0, -21.0, -17.0, 0.4), box(69.4, 74.8, -21.6, -16.4, T + 3.0, T + 6.2))
pr += box(69.4, 74.8, -21.6, -16.4, T + 6.19, T + 6.8)
ek.append(pr)
cam.append(box(74.3, 75.0, -20.8, -17.2, T + 3.6, T + 5.8) ^ pr)
# antenler
for x, y, h in ((6.8, -18.0, 15.0), (6.8, 18.0, 15.0)):
    a = cylz(x, y, 58.0, T + h, 0.75, seg=12) + cylz(x, y, 58.0, T + 3.0, 1.8, 1.0, 24)
    ek.append(a)
    koyu.append(a)


def ayna(x, s, yb, zb, yk, gy, gz):
    """(yb, zb)'den 45 derece kolla cikan ayna; kafa merkezi |y| = yk."""
    zk = zb + (yk - yb)
    kol = hull(box(x - 0.8, x + 0.8, s * (yb - 1.2), s * (yb + 0.2), zb - 0.9, zb + 0.9),
               box(x - 0.8, x + 0.8, s * (yk - 0.8), s * (yk + 0.8), zk - 0.9, zk + 0.9))
    kafa = hull(box(x - 1.0, x + 1.0, s * (yk - 0.8), s * (yk + 0.8), zk - 0.2, zk + 0.2),
                box(x - 1.0, x + 1.0, s * (yk - gy / 2), s * (yk + gy / 2), zk + gy / 2, zk + gy / 2 + gz))
    ayn = box(x - 1.2, x - 0.6, s * (yk - gy / 2 + 0.5), s * (yk + gy / 2 - 0.5), zk + gy / 2 + 0.4, zk + gy / 2 + gz - 0.5)
    return kol + kafa, ayn


for s in (1, -1):
    for args in ((97.0, s, 25.3, 43.0, 33.0, 4.2, 6.0), (119.0, s, 23.0, 46.0, 30.0, 3.8, 4.6)):
        g, a = ayna(*args)
        ek.append(g - a)
        koyu.append(g)
        sonra.append(a ^ g)
        cam.append(a)

# kaput ustu
for s in (1, -1):
    ek.append(xz([[108, 45.0], [134, 43.0], [134, 47.3], [108, 50.3]], s * 10.0 - 0.6, s * 10.0 + 0.6))
    for x in (103.0, 126.0):
        ek.append(cylz(x, s * 16.0, 44.0, 51.0 - (x - 96) * 0.105, 0.8, seg=12))
ek.append(xz([[111, 45.0], [125, 44.0], [125, 49.0], [111, 50.4]], -6.5, 6.5))

# izgara ust yarisi
def izgara_blok():
    return hull(box(137.0, 145.0, -12.5, 12.5, 24.0, 24.1), box(137.0, 142.6, -12.5, 12.5, 46.4, 46.5))


louvre = []
for z in np.arange(30.0, 45.5, 2.3):
    x = 145.0 - (z - 24.0) * 2.4 / 22.4
    louvre.append(hull(box(x - 0.3, x, -12.0, 12.0, z - 0.9, z - 0.85), box(x - 0.3, x + 1.0, -12.0, 12.0, z, z + 0.7)))
louvre = union(louvre)
ek.append(izgara_blok())
sonra.append(louvre ^ box(130, 160, -30, 30, ZU, 70))
koyu.append(box(141.0, 145.4, -12.0, 12.0, 24, 46) - louvre - box(130, 144.0 - 1.6, -30, 30, 0, 90))

ust += union(ek)
ust -= union(oyuk)
ust += union(sonra)
ust = ust - box(-20, 180, -60, 60, 0, ZU)
STEPNE_BOS = cylx(-20.0, XR - 0.02, SY, SZ, WR + 0.2, 96)         # lastigin oturdugu yer bos kalsin
ust -= STEPNE_BOS

# ------------------------------------------------------------ ALT SASE (ters basilir: egimler ustten asagi daralir)
def kesitli(x0, x1, yari, zalt, pah_y, pah_z, zu=ZU):
    return c_yz(cs([(-yari, zu), (-yari, zalt + pah_z), (-(yari - pah_y), zalt), (yari - pah_y, zalt), (yari, zalt + pah_z), (yari, zu)]), x0, x1)


alt = kesitli(12.0, 134.0, TW, 13.0, 6.0, 5.0)                   # merkez tekne
alt += kesitli(40.5, 90.0, HW, 24.0, 2.0, 2.0)                   # kapilarin alt yarisi
alt += kesitli(123.0, 140.0, 25.0, 26.0, 3.0, 3.0)               # on far govdesi
alt += kesitli(124.0, 141.0, 17.0, 15.0, 3.0, 3.0)               # tampon arkasi
alt += kesitli(XR, 11.0, HW, 25.0, 3.0, 3.0)                     # arka duvar
alt += c_yz(cs([(-13.0, ZU), (13.0, ZU), (13.0, 27.0), (6.0, 20.0), (-6.0, 20.0), (-13.0, 27.0)]), XR, 13.0)
alt += kesitli(XR, 41.0, TW, 26.0, 2.0, 2.0)

aek, aoyuk, asonra, akoyu, akrem, akirmizi, amercek = [], [], [], [], [], [], []

# camurluklar: genis, koseli
DIS = {0: [(9.0, 23.0), (14.0, ZU), (38.0, ZU), (43.0, 26.0)], 1: [(87.0, 27.0), (93.0, ZU), (120.0, ZU), (129.0, 34.0), (132.0, 27.0)]}
IC = {0: [(10.6, 20.0), (15.0, 32.0), (36.0, 32.0), (41.0, 20.0)], 1: [(89.0, 22.0), (95.5, 32.0), (118.5, 32.0), (125.0, 28.0), (129.5, 22.0)]}
for i in (0, 1):
    kemer = cs(DIS[i]) - cs(IC[i])
    ust_x = (14.0, 38.0) if i == 0 else (93.0, 120.0)
    for s in (1, -1):
        aek.append(c_xz(kemer, s * 27.0, s * 34.6))
        aek.append(box(ust_x[0], ust_x[1], s * (TW - 0.5), s * 34.6, 32.0, ZU))
        for x in np.linspace(ust_x[0] + 2, ust_x[1] - 2, 5):
            aek.append(civata_y(float(x), 36.5, s, 34.6, 0.6))

# dingil tasiyicilari, yaylar
yuvalar = []
for xc in AKS:
    for s in (1, -1):
        mil = Manifold.cylinder(22.05 - TW + 1, 4.8, 4.8, 48).rotate([-90, 0, 0]).translate([xc, TW - 1, WZ])
        blok = hull(box(xc - 4.8, xc + 4.8, TW - 1, 22.05, 31.0, 33.0), mil)
        blok = blok if s > 0 else blok.mirror([0, 1, 0])
        aek.append(blok)
        akoyu.append(blok)
        for dx in (-6.8, 6.8):
            yay = cylz(xc + dx, s * 18.4, 19.0, 33.0, 1.8, seg=24)
            for z in np.arange(20.0, 31.0, 1.8):
                yay -= cylz(xc + dx, s * 18.4, z, z + 0.6, 3, seg=24) - cylz(xc + dx, s * 18.4, z - 1, z + 1, 1.3, seg=24)
            aek.append(yay)
            akoyu.append(yay)
        yuvalar.append(teker_yuva(xc - s * PIN_DX, WZ, s, 22.05, 0.15))

# yan sandiklar, basamak borusu
for s in (1, -1):
    san = c_yz(cs([(s * 16.0, ZU), (s * 29.6, ZU - 8), (s * 29.6, 15.0), (s * 28.0, 14.0), (s * 16.0, 14.0)][::s]), 42.0, 87.0)
    san = c_yz(cs([(s * 16.0, 28.0), (s * 27.6, 28.0), (s * 27.6, 27.0), (s * 29.6, 25.0), (s * 29.6, 15.0), (s * 28.4, 14.0), (s * 16.0, 14.0)][::s]), 42.0, 87.0)
    san += box(42.0, 87.0, s * 16.0, s * 26.0, 27.5, ZU - 4)
    san -= box(63.2, 64.8, s * 27.0, s * 40, 0, 29)
    aek.append(san)
    akoyu.append(san)
    for x0, x1 in ((43.5, 61.8), (66.2, 85.5)):
        aoyuk.append(duz(cerceve(rect(x0, 16.0, x1, 23.5), 0.5), s, -0.45, 1, 29.6))
        for x in (x0 + 4, x1 - 5.5):
            k = kab(x, x + 1.6, 21.0, 22.4, s, 0.6, 29.6, -1)
            aek.append(k)
            akoyu.append(k)
    ray = hull(box(42.0, 87.0, s * 25.0, s * 31.4, 12.6, 14.2), box(42.0, 87.0, s * 25.0, s * 29.4, 16.0, 16.4))
    aek.append(ray)
    akoyu.append(ray)
    # kapi oluklari ve civatalar (ust parcadan devam)
    for x0, x1 in KAPILAR:
        aoyuk.append(duz(cerceve(rect(x0, 29.0, x1, ZU + 5), 0.5), s, -0.45, 1))
        aek.append(kab(x1 - 1.2, x1 + 1.6, 32.0, 34.2, s, 0.6, yon=-1))
    for x in np.arange(43.0, 90.0, 4.6):
        if not any(a - 1.5 < x < a + 1.5 for a, _ in KAPILAR) and not any(b - 1.5 < x < b + 1.8 for _, b in KAPILAR):
            aek.append(civata_y(float(x), 38.4, s))
    # arka kose: kutu ve camurluk paspasi
    aek.append(box(XR, 10.0, s * 24.0, s * HW, 22.0, ZU))
    pas = box(9.0, 10.4, s * 22.6, s * 33.8, 17.0, 24.5) + box(9.0, 12.0, s * 27.0, s * 33.8, 23.0, 25.0)
    aek.append(pas)
    akoyu.append(pas)

# on: tampon, vinc, zincir, far kutulari
tampon = hull(box(139.0, 148.5, -23.0, 23.0, 16.0, 22.0), box(139.0, 144.0, -31.0, 31.0, 16.0, 22.0))
tampon += hull(box(139.0, 148.5, -23.0, 23.0, 21.9, 22.0), box(139.0, 144.0, -31.0, 31.0, 21.9, 22.0),
              box(137.0, 139.4, -31.0, 31.0, 30.9, 31.0))
aek.append(tampon)
aek.append(izgara_blok() ^ box(130, 160, -30, 30, 0, ZU))
asonra.append(louvre ^ box(130, 160, -30, 30, 0, ZU))
akoyu.append(box(141.0, 145.4, -12.0, 12.0, 29, 46) - louvre - box(130, 142.4, -30, 30, 0, 90))
# vinc yuvasi
aoyuk.append(box(147.0, 152, -8.0, 8.0, 17.2, 22.6))
def silindir_y(r, y0, y1):
    return Manifold.cylinder(y1 - y0, r, r, 48).rotate([-90, 0, 0]).translate([147.2, y0, 19.9])


tambur = hull(silindir_y(1.6, -6.0, 6.0), box(146.8, 148.2, -6.0, 6.0, 22.4, 22.7))
for y in np.arange(-4.5, 4.6, 1.3):
    tambur -= box(148.2, 150, y - 0.25, y + 0.25, 17, 23)
merd = union(box(147.6, 149.2, y - 0.6, y + 0.6, 17.0, 22.8) for y in (-7.0, 7.0))
merd += box(147.6, 149.2, -7.0, 7.0, 21.9, 22.8)
asonra += [tambur, merd]
akoyu += [tambur, merd]
for s in (1, -1):                                                              # ceki kancalari ve zincir
    for k in range(5):
        y = s * (19.0 - k * 2.4)
        z = 17.6 - 1.2 * np.sin(np.pi * k / 5)
        bak = box(147.6, 149.3, y - 1.5, y + 1.5, z - 0.8, z + 0.8)
        bak -= box(148.6, 150, y - 0.6, y + 0.6, z - 0.25, z + 0.25)
        asonra.append(bak)
        akoyu.append(bak)
    kan = cylx(148.0, 150.0, s * 20.0, 18.0, 2.2, 32) - cylx(140, 160, s * 20.0, 18.0, 0.8, 16)
    asonra.append(kan)
    akoyu.append(kan)
    # far kutulari (pahli, ust kisim led siralari)
    y0, y1 = sorted((s * 14.0, s * 31.0))
    pod = hull(box(133.0, 141.4, y0, y1, 34.0, ZU), box(133.0, 139.4, y0, y1, 27.0, ZU))
    aek.append(pod)
    aek.append(box(123.0, 134.0, s * 24.0, s * 31.0, 27.0, ZU))
    ya, yb = sorted((s * 16.0, s * 29.0))
    aoyuk.append(box(140.4, 150, ya, yb, 35.4, 38.6))
    akoyu.append(box(139.6, 141.6, ya - 0.6, yb + 0.6, 34.8, 39.2))
    for k in range(4):
        y = s * (18.0 + 3.0 * k)
        l = cylx(140.2, 141.5, y, 37.0, 1.15, 24)
        asonra.append(l)
        amercek.append(l)
    for y, z in ((s * 26.5, 31.0), (s * 22.5, 31.0)):
        l = cylx(139.0, 141.0, y, z, 1.3, 32)
        asonra.append(l)
        akrem.append(l ^ cylx(140.4, 141.5, y, z, 0.95, 24))

# arka yuz alt
aoyuk.append(c_yz(cerceve(rect(-1.0, 25.0, 19.0, 60.0), 0.55), XR - 1.5, XR + 0.5))
for s in (1, -1):
    y0, y1 = sorted((s * 15.0, s * 24.0))
    k_ = box(XR - 1.0, XR + 0.5, y0, y1, 26.0, 31.2)
    aek.append(k_)
    for i in range(3):
        l = box(XR - 1.4, XR - 0.9, y0 + 0.8 + i * 2.8, y0 + 2.8 + i * 2.8, 26.8, 30.4)
        aek.append(l)
        (akirmizi if i != 1 else akrem).append(l)
bas = hull(box(XR - 1.0, XR + 2.0, -1.0, 19.0, 22.0, 24.0), box(XR, XR + 2.0, -1.0, 19.0, 26.9, 27.0)) + box(XR, XR + 2.0, 1.0, 3.0, 22.0, 30) + box(XR, XR + 2.0, 15.0, 17.0, 22.0, 30)
aek.append(bas)
akoyu.append(bas)
ceki = box(XR, 14.0, -6.0, 6.0, 16.0, 22.0) - box(0, 20, -3.6, -2.2, 17.0, 21.0) - box(0, 20, 2.2, 3.6, 17.0, 21.0)
aek.append(ceki)
akoyu.append(ceki)
for y in (-6.0, 6.0):                                                           # alt yuz kirisleri
    for x in np.arange(40.0, 100.0, 12.0):
        aoyuk.append(box(x, x + 0.7, y - 2.5, y + 2.5, 12.0, 13.6))

alt += union(aek)
alt -= union(aoyuk)
alt += union(asonra)
alt = alt - box(-20, 180, -60, 60, ZU, 120)
alt -= union(yuvalar)
alt -= cylx(-20.0, XR - 0.02, SY, SZ, WR + 0.2, 96)

# ------------------------------------------------------------ gecmeler: alt - ust (tek D kama)
PIM_X = 68.0
D_GOV = d_sect(4.0, 2.4).rotate(-90)
pim = peg(D_GOV, 4.2, 0.6) + peg(D_GOV, 4.2, 0.6).mirror([0, 0, 1])
pim = pim.translate([PIM_X, 0, ZU])
alt -= socket(D_GOV, 4.6).mirror([0, 0, 1]).translate([PIM_X, 0, ZU])
ust -= socket(D_GOV, 4.6).translate([PIM_X, 0, ZU])
J += [Joint("alt-ust: D kama alt yarim", "pim", "alt_sase", pim ^ box(0, 160, -30, 30, 0, ZU), None, (0, 0, 1), 4.2),
      Joint("alt-ust: D kama ust yarim", "ust_govde", "pim", pim ^ box(0, 160, -30, 30, ZU, 90), None, (0, 0, 1), 4.2)]

# ------------------------------------------------------------ tekerler ve stepne
tekerler, teker_renk = {}, {}
for ad, xc, s in (("teker_sol_on", AKS[1], 1), ("teker_sol_arka", AKS[0], 1), ("teker_sag_on", AKS[1], -1), ("teker_sag_arka", AKS[0], -1)):
    tekerler[ad], teker_renk[ad], p = teker_koy(xc, WZ, s, WIN)
    J.append(Joint(f"{ad}: D pim", ad, "alt_sase", p, None, (0, s, 0), 4.5))


def arkaya(m):
    """Yerel teker (dis yuz +y, D duzu +z) -> arka yuz (dis yuz -x)."""
    return m.rotate([0, 0, 90]).translate([SIN, SY, SZ])


s_pim = arkaya(peg(D_TEK, 4.65).rotate([90, 0, 0]).translate([-PIN_DX, 0, 0]))
stepne = arkaya(TEKER) + s_pim
s_jant = arkaya(JANT)
stepne_renk = {"lastik": arkaya(TEKER) - s_jant - arkaya(TABAN), "jant": s_jant, "koyu": (s_pim - arkaya(TEKER)) + arkaya(TABAN)}
ust -= arkaya(socket(D_TEK, 4.9, 0.25).rotate([90, 0, 0]).translate([-PIN_DX, 0.15, 0]))
J.append(Joint("stepne: D pim", "stepne", "ust_govde", s_pim, None, (-1, 0, 0), 4.5))

# ------------------------------------------------------------ kule
D_KULE = d_sect(3.0, 1.9).rotate(-90)
KZ = T + 1.2
jk = dik_gecme("kule: D pim", "kule", "ust_govde", D_KULE, KX, KY, KZ, 4.5)
J.append(jk)
ust += jk.pin
Z = KZ
kule = cylz(KX, KY, Z, Z + 2.0, 9.6, seg=96) - (cylz(KX, KY, Z + 1.0, Z + 1.5, 12, seg=96) - cylz(KX, KY, Z, Z + 3, 9.0, seg=96))
kule += hull(cylz(KX, KY, Z + 1.9, Z + 2.0, 7.0), box(KX - 5.5, KX + 4.5, KY - 5.0, KY + 5.0, Z + 6.0, Z + 6.2))
kule += box(KX - 5.0, KX + 4.0, KY - 4.0, KY + 4.0, Z + 6.0, Z + 11.0)
govde_k = xz([[KX - 6.0, Z + 10.0], [KX + 5.0, Z + 10.0], [KX + 7.0, Z + 12.0], [KX + 7.0, Z + 15.0], [KX + 4.0, Z + 17.0], [KX - 6.0, Z + 17.0]], KY - 3.6, KY + 3.6)
govde_k += hull(box(KX - 5.0, KX + 4.0, KY - 3.6, KY + 3.6, Z + 9.0, Z + 9.1), box(KX - 6.0, KX + 5.0, KY - 3.6, KY + 3.6, Z + 10.0, Z + 10.1))
kule += govde_k
# sag kalkan levhasi (ust kosesi kirik)
kalkan = xz([[KX - 9.0, Z + 12.0], [KX - 5.0, Z + 8.0], [KX + 1.0, Z + 8.0], [KX + 4.0, Z + 11.0], [KX + 4.0, Z + 17.0], [KX - 2.0, Z + 20.5], [KX - 9.0, Z + 20.5]], KY - 8.4, KY - 6.6)
kule += kalkan
kule += hull(box(KX - 5.0, KX + 1.0, KY - 4.2, KY - 3.5, Z + 4.0, Z + 11.0), box(KX - 5.0, KX + 1.0, KY - 7.4, KY - 6.8, Z + 8.0, Z + 11.0))
# muhimmat sandigi (sol)
sand = hull(box(KX - 5.0, KX + 1.0, KY + 3.4, KY + 3.6, Z + 6.5, Z + 16.0), box(KX - 5.0, KX + 1.0, KY + 3.4, KY + 8.6, Z + 11.5, Z + 16.0))
sand -= box(KX - 4.4, KX + 0.4, KY + 7.9, KY + 10, Z + 12.4, Z + 15.2) - box(KX - 2.4, KX - 1.6, KY, KY + 12, Z + 12, Z + 16)
kule += sand
# ust siper, arkaya ve one tasan (alti 45 derece)
kule += xz([[KX - 6.0, Z + 15.6], [KX - 7.4, Z + 17.0], [KX - 7.4, Z + 18.2], [KX + 8.2, Z + 18.2], [KX + 8.2, Z + 17.2], [KX + 6.0, Z + 15.0], [KX, Z + 16.0]], KY - 4.6, KY + 4.2)
# optik
kule -= box(KX + 5.4, KX + 9, KY - 3.3, KY - 0.7, Z + 12.4, Z + 14.6)
optik = box(KX + 4.8, KX + 5.4, KY - 3.3, KY - 0.7, Z + 12.4, Z + 14.6) + cylx(KX + 5.3, KX + 6.2, KY - 2.0, Z + 13.5, 0.85, 24)
kule += optik
for y, z in ((KY - 8.4, Z + 10.0), (KY - 8.4, Z + 18.5)):
    for x in (KX - 5.0, KX - 1.5, KX + 1.5):
        kule += civata_y(x, z, -1, -y, 0.45)
NY, NZ = KY + 1.7, Z + 14.4
NB = 2.05
kule += hull(box(KX + 3.9, KX + 4.0, NY - NB, NY + NB, Z + 8.0, Z + 8.1), box(KX + 4.0, KX + 8.6, NY - NB, NY + NB, Z + 12.6, Z + 16.4))
NX = KX + 8.6
kule -= jk.yuva
PIM = CrossSection([[[-1.1, -0.7], [0.9, -0.7], [-0.7, 0.7], [-1.1, 0.7]]])     # donuk girmez


def pim_prizma(kesit, x0, x1):
    return kesit.translate([NY, NZ]).extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


YUVA = PIM.offset(CL, JoinType.Miter, 4.0)
kule -= pim_prizma(YUVA, NX - 4.1, NX + 0.1)
kule -= hull(pim_prizma(YUVA, NX - 0.2, NX - 0.19), pim_prizma(YUVA.offset(0.2, JoinType.Round), NX, NX + 0.1))
namlu = pim_prizma(PIM, NX - 3.8, NX + 0.01) + box(NX, NX + 13.0, NY - 0.8, NY + 0.8, NZ - 0.7, NZ + 0.9) \
    + box(NX, NX + 3.0, NY - 1.0, NY + 1.0, NZ - 0.7, NZ + 1.1) + box(NX + 10.2, NX + 13.0, NY - 1.1, NY + 1.1, NZ - 0.7, NZ + 1.1)
J.append(Joint("namlu: yamuk pim", "namlu", "kule", namlu ^ box(0, NX, -30, 30, 0, 120), None, (1, 0, 0), 3.8))


# ------------------------------------------------------------ renk (baski geometrisini degistirmez)
def boya(m, ozel):
    out, kalan = {}, m
    for renk, hacim in ozel:
        p = kalan ^ hacim
        out[renk] = out.get(renk, Manifold()) + p
        kalan -= p
    out["kum"] = kalan
    return out


ust_renk = boya(ust, [("cam", union(cam) + optik), ("krem", union(krem)), ("kirmizi", union(kirmizi)), ("koyu", union(koyu))])
alt_renk = boya(alt, [("beyaz", union(amercek)), ("krem", union(akrem)), ("kirmizi", union(akirmizi)), ("koyu", union(akoyu))])

# ------------------------------------------------------------ parcalar
PARCALAR = {
    "alt_sase": (alt, alt_renk),
    "ust_govde": (ust, ust_renk),
    **{a: (tekerler[a], teker_renk[a]) for a in tekerler},
    "stepne": (stepne, stepne_renk),
    "kule": (kule, {"kum": kule - optik, "cam": kule ^ optik}),
    "namlu": (namlu, {"koyu": namlu}),
    "pim": (pim, {"koyu": pim}),
}
PIM_YAT = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]        # D kamanin duz yuzu tablaya
STL = {"1_alt_sase": (alt, [[1, 0, 0], [0, -1, 0], [0, 0, -1]]),
       "2_ust_govde": (ust, DIK),
       "3_teker_5adet": (tekerler["teker_sol_on"], YATIK(1)),
       "4_kule": (kule, DIK),
       "5_namlu": (namlu, DIK),
       "6_kama": (pim, PIM_YAT)}

# ------------------------------------------------------------ stand
CUKUR, KAL = 1.0, 5.0
levha, kabart = stand_levha(-13.0, 160.0, -47.0, 39.0, CUKUR, KAL, "EJDER YALÇIN")
for x in AKS:
    for s in (1, -1):
        yuva = Manifold.cylinder(GEN + 0.3, WR + 0.15, WR + 0.15, 96).rotate([-90, 0, 0]).translate([x, WIN - 0.15, WZ])
        levha -= yuva if s > 0 else yuva.mirror([0, 1, 0])
STL["7_stand"] = (levha + kabart, DIK)


M = {"ad": "ejder_yalcin", "parcalar": PARCALAR, "stl": STL, "stand_renk": {"stand": levha, "beyaz": kabart}, "stand_alt": CUKUR - KAL - 0.02,
     "merkez": [74, 0, 38], "joints": J,
     "explode": {"alt_sase": [0, 0, 0], "ust_govde": [0, 0, 44], "pim": [0, 0, 22], "kule": [0, 0, 74], "namlu": [20, 0, 74],
                 "teker_sol_on": [0, 28, 0], "teker_sol_arka": [0, 28, 0], "teker_sag_on": [0, -28, 0], "teker_sag_arka": [0, -28, 0],
                 "stepne": [-30, 0, 44]},
     "shots": [["render_34.png", [400, 290, 200], [72, 0, 36], 80, 0, [1600, 1100], 1, 0],
               ["render_yan.png", [72, 700, 44], [72, 0, 44], 0, 180, [1800, 1000], 0, 0],
               ["render_yan_sag.png", [72, -700, 44], [72, 0, 44], 0, 180, [1800, 1000], 0, 0],
               ["render_on.png", [700, 0, 46], [72, 0, 46], 0, 112, [1300, 1200], 0, 0],
               ["render_arka.png", [-560, 0, 46], [72, 0, 46], 0, 112, [1300, 1200], 0, 0],
               ["render_arka_34.png", [-260, -270, 200], [68, 0, 36], 80, 0, [1600, 1100], 1, 0],
               ["render_ust.png", [72, 0, 700], [72, 0, 0], 0, 184, [1800, 950], 0, 0],
               ["render_stand.png", [390, -340, 240], [74, -4, 30], 72, 0, [1600, 1100], 1, 1],
               ["render_stand_yazi.png", [153.7, -44, 300], [153.7, -44, 0], 0, 12, [1200, 700], 1, 1],
               ["render_detay_on.png", [290, 150, 120], [120, 4, 42], 95, 0, [1600, 1100], 1, 0],
               ["render_detay_yan.png", [110, 240, 100], [64, 10, 46], 90, 0, [1600, 1100], 1, 0]],
     "parcalar_cam": [[440, -440, 370], [74, 0, 60], 66],
     "kesitler": [(["alt_sase", "ust_govde", "pim", "kule"], box(-20, 180, KY, 60, -5, 100), 0, [0, 0, 0]),
                  (["alt_sase", "teker_sol_on", "teker_sag_on"], box(AKS[1] - 0.01, AKS[1] + 0.01, -40, 40, -5, ZU), 90, [235, 0, 0]),
                  (["ust_govde", "stepne"], box(-30, 30, SY - 0.01, SY + 0.01, 28, 66), 0, [310, 0, 0]),
                  (["kule", "namlu"], box(NX - 16, NX + 16, NY - 0.01, NY + 0.01, KZ, 100), 0, [215, 0, 0])],
     "montaj_cam": [[160, -700, 38], [160, 0, 38], 370]}

if __name__ == "__main__":
    yaz(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__)), M)
