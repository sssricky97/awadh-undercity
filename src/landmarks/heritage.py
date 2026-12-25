"""Heritage buildings of Lucknow. Real places and names; sizes from OSM outlines, looks from freely licensed photos."""
import math

from kit import *

CREAM, WHITE, BUFF, LIME, DARK, GOLD, OCHRE = 0xefe3c8, 0xf6f1e6, 0xd9bf94, 0xe8ddc6, 0x2a221c, 0xd9a53a, 0xe2b765


def shahnajaf():
    """Shah Najaf Imambara: a wide low white dome in the middle of an arcaded court with round corner towers."""
    m = Model(); W = 84
    m.box(0, 0, W + 6, W + 6, 0, .5, STONE, 0xd8cdb8)
    def side(w, z):
        g = z > 0
        n = 8
        for a, b in ((-w / 2 + 5, -8), (8, w / 2 - 5)):
            m.arcade(a, b, z, .5, 7, n, PLASTER, WHITE, 'point', .6, .74, 1.2, rim=0xe2d3b4, flush=False)
        m.arcade(-8, 8, z + .02, .5, 7, 3, PLASTER, WHITE, 'point', .55, .74, 1.2, flush=False)
        m.box(0, z - 4, w - 8, 7.6, 7, 7.3, PLASTER, LIME, sides=False)
        m.box(0, z - 7.9, w - 16, .4, .5, 7.3, PLASTER, WHITE)
        m.kangura(-w / 2 + 5, w / 2 - 5, z, 7.3, 1.1, 1.3, WHITE)
    m.around(W, W, side)
    m.solid([(-W / 2, -W / 2), (W / 2, -W / 2), (W / 2, W / 2), (-W / 2, W / 2)])
    for x in (-1, 1):
        for z in (-1, 1):
            with m.at(x * (W / 2 - 3), 0, z * (W / 2 - 3)):
                m.lathe([(7, 0), (6.6, 7.2), (7, 7.3), (7, 8.4), (6.5, 8.4), (0, 8.4)], 24, PLASTER, WHITE)
    # tall gate in the middle of the front
    m.box(0, W / 2 - 1, 15, 5, .5, 12, PLASTER, WHITE)
    m.arcade(-6.4, 6.4, W / 2 + 1.55, .5, 12.6, 1, PLASTER, WHITE, 'cusp', .5, .7, 1.4, rim=OCHRE)
    for x in (-7.2, 7.2):
        m.minaret(x, W / 2 + .8, .5, 1.0, 13, 3, WHITE, top='round', band=OCHRE)
    m.kangura(-6.5, 6.5, W / 2 + 1.6, 12.6, 1.4, 1.3, WHITE)
    m.fish(-2.2, W / 2 + 1.65, 10.4, 1.5, 1, OCHRE); m.fish(2.2, W / 2 + 1.65, 10.4, 1.5, -1, OCHRE)
    m.steps(12, W / 2 + 1.6, .5, 3, .5)
    # the shrine: square block, balustrade tiers, the great low dome and its long gold finial
    m.box(0, 0, 46, 46, .5, 10.5, PLASTER, WHITE)
    m.around(46, 46, lambda w, z: m.arcade(-w / 2 + 2, w / 2 - 2, z + .05, .6, 9.6, 7, PLASTER, WHITE, 'point', .5, .72, .5, rim=0xe2d3b4))
    m.cornice(46, 46, 10.5, .7, .5, PLASTER, WHITE)
    m.around(46, 46, lambda w, z: m.arcade(-w / 2, w / 2, z, 11, 12.8, 22, PLASTER, WHITE, 'round', .6, .7, .3, back=None))
    with m.at(0, 11):
        m.lathe([(19.5, 0), (19.5, 2.2), (18.6, 2.3), (18.6, 3.9), (17.6, 4)], 40, PLASTER, WHITE)
        m.lathe([(17.6, 4), (17, 6.2), (15.2, 8.6), (12.2, 10.7), (8.4, 12.4), (4.6, 13.7), (2.2, 14.6), (1.5, 15.6), (0, 15.8)], 40, PLASTER, 0xf8f6f0)
        m.finial(15.2, 9, GOLD)
        for i in range(8):
            a = TAU * (i + .5) / 8; m.chhatri(math.sin(a) * 20.5, math.cos(a) * 20.5, 1.8, 1.25, 8, WHITE, 'round')
    return m


def satkhanda():
    """Satkhanda: the watch tower that was to have seven floors and stopped at four, red brick with pale arches."""
    m = Model(); B, S = 0xd9956f, 0xf0dfbd
    m.box(0, 0, 30, 26, 0, 1.2, STONE, 0xcbb898, solid=True)
    m.steps(8, 13, 1.2, 4)
    y = 1.2
    for i, (w, d, h, n) in enumerate([(23, 19, 9.6, 5), (18.5, 15, 8.8, 4), (14.4, 11.6, 8.2, 3), (10.6, 8.4, 7.4, 2)]):
        # corners cut: an octagon with four long sides
        c = 3.2 - i * .4
        ring = [(-w / 2 + c, d / 2), (w / 2 - c, d / 2), (w / 2, d / 2 - c), (w / 2, -d / 2 + c), (w / 2 - c, -d / 2), (-w / 2 + c, -d / 2), (-w / 2, -d / 2 + c), (-w / 2, d / 2 - c)]
        m.prism([(a * .95, b * .95) for a, b in ring], y, y + h, PLASTER, B, top=(STONE, 0xb9a583))
        def side(ww, z, k=n, cc=c, yy=y, hh=h):
            m.arcade(-ww / 2 + cc, ww / 2 - cc, z, yy, yy + hh, k, PLASTER, B, 'round', .58, .74, .9, back=(PLAIN, 0x1d1613), rim=S)
        m.around(w, d, side)
        for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            x0, z0 = a * (w / 2 - c / 2), b * (d / 2 - c / 2)
            with m.at(x0, 0, z0, turn=math.degrees(math.atan2(a, b))):
                q = c * .7
                m.arcade(-q, q, .0, y, y + h, 1, PLASTER, B, 'round', .5, .7, .6, back=(PLAIN, 0x1d1613), rim=S)
        for yy, o, hh in ((y + h * .88, .28, .3), (y + h - .1, .6, .55)):
            m.prism([(a * (1 + o * 2 / w), b * (1 + o * 2 / d)) for a, b in ring], yy, yy + hh, PLASTER, S)
        y += h + .4
    # broken top: stumps of the fifth floor
    for x, z, h in ((-4.2, 3, 3.2), (-1.4, 3, 1.8), (4.2, 3, 2.6), (4.2, -2.6, 1.6), (-4.2, -2.6, 2.3)):
        m.box(x, z, 1.5, 1.4, y, y + h, PLASTER, B)
    return m


def gallery():
    """Husainabad Picture Gallery (Baradari): long two-storey arcades by the tank, brick red with cream trim."""
    m = Model(); R, C = 0xe08a68, 0xf1e2c2; W, D = 44, 30
    m.box(0, 0, W + 7, D + 8, 0, 1.3, STONE, 0xd2c3a6, solid=True); m.steps(16, D / 2 + 4, 1.3, 5)
    m.box(0, 0, W - 5, D - 5, 1.3, 14.4, BRICK, R, top=(STONE, 0xb8aa8e))
    def side(w, z):
        n = 9 if w > 35 else 6
        m.arcade(-w / 2, w / 2, z, 1.3, 7.8, n, PLASTER, R, 'round', .62, .78, 1.2, rim=C, flush=False)
        m.arcade(-w / 2, w / 2, z, 8.3, 13.6, n, PLASTER, R, 'round', .56, .78, 1.0, rim=C, flush=False)
        for i in range(n + 1):
            x = -w / 2 + w * i / n; m.box(x, z + .2, .55, .5, 1.3, 13.6, PLASTER, C)
    m.around(W, D, side)
    m.cornice(W, D, 7.75, .7, .5, PLASTER, C); m.cornice(W, D, 13.6, .9, .6, PLASTER, C)
    m.around(W, D, lambda w, z: m.arcade(-w / 2, w / 2, z, 14.2, 15.5, round(w / 1.6), PLASTER, C, 'round', .6, .7, .25, back=None))
    # raised middle with a curved gable, corner kiosks
    m.box(0, D / 2 - 1, 12, 4, 14.2, 18, PLASTER, R, top=(PLASTER, C)); m.arcade(-5.6, 5.6, D / 2 + 1.05, 14.3, 18, 3, PLASTER, R, 'round', .6, .75, .5, rim=C)
    m.lathe([(6.2, 0), (6.2, .5), (0, .5)], 1, PLASTER, C)
    with m.at(0, 18, D / 2 + 1):
        g = [(-6.3, 0), (6.3, 0), (6.3, .7), (4.4, 1.0), (3, 2.3), (0, 3.2), (-3, 2.3), (-4.4, 1.0), (-6.3, .7)]
        for i in range(1, len(g) - 1): m.face([(*g[0], 0), (*g[i], 0), (*g[i + 1], 0)], PLASTER, C)
    for x in (-1, 1):
        for z in (-1, 1): m.chhatri(x * (W / 2 - 1.6), z * (D / 2 - 1.6), 14.2, 2.0, 8, C, 'round')
    return m


def _mosque(m, w, d, h, tint, trim, domes, pish, n=5, kind='pear', minar=None):
    """Prayer hall facing +z: arches, tall middle portal, three domes, two minarets."""
    m.box(0, -d / 2, w, d, 0, h, PLASTER, tint, top=(STONE, 0xcdbf9f), solid=True)
    pw, ph = pish
    bay = (w - pw) / 2
    for a, b in ((-w / 2, -pw / 2), (pw / 2, w / 2)):
        m.arcade(a, b, .05, .4, h - .6, n, PLASTER, tint, 'cusp', .64, .74, 1.6, rim=trim)
        m.kangura(a, b, 0, h, 1.5, 1.5, tint)
    m.cornice(w, .2, h - .5, .5, .5, PLASTER, trim)
    m.box(0, -2, pw, 4.4, 0, ph, PLASTER, tint)
    m.arcade(-pw / 2, pw / 2, .3, .3, ph, 1, PLASTER, tint, 'cusp', .62, .74, 3.0, back=(PLASTER, shade(tint, .55)), rim=trim)
    m.arcade(-pw * .28, pw * .28, -2.6, .3, ph * .5, 1, PLASTER, trim, 'cusp', .6, .8, .5)
    m.kangura(-pw / 2, pw / 2, .3, ph, 1.7, 1.5, tint)
    for x in (-pw / 2 - .4, pw / 2 + .4): m.minaret(x, 0, 0, 1.15, ph + 2.2, 4, tint, band=trim)
    for x, r, kk in domes:
        with m.at(x, 0, -d * .55): m.dome(r, h, kk, tint, PLASTER, 32, 0, .5, .5, GOLD)
    if minar:
        r, mh, t = minar
        for x in (-w / 2 - r * .6, w / 2 + r * .6): m.minaret(x, -r, 0, r, mh, t, tint, band=trim); m.solid([(x - r, -2 * r), (x + r, -2 * r), (x + r, 0), (x - r, 0)])


def jama():
    """Jama Masjid, Husainabad: buff stucco, three pear domes, towering minarets; faces east."""
    m = Model(); T, C = 0xe7d3a8, 0xf3e6c8
    m.box(0, 0, 80, 52, 0, 1.8, STONE, 0xd8c8a8); m.solid([(-40, -26), (40, -26), (40, 26), (-40, 26)]); m.steps(26, 26, 1.8, 6, .5)
    with m.at(0, 1.8, 2): _mosque(m, 66, 24, 15.5, T, C, [(0, 9.2, 'pear'), (-20, 7, 'pear'), (20, 7, 'pear')], (17, 23), 3, minar=(2.7, 41, 4))
    for x in (-38, 38): m.chhatri(x, 24, 1.8, 1.8, 8, C)
    return m


def teele():
    """Teele Wali Masjid: white mosque with three domes on its mound above the crossing; faces east."""
    m = Model(); W_ = 0xf7f3ea; G = 0xdfe7d8
    # the teela: grass mound with a stone retaining wall
    m.prism([(-56, -40), (56, -40), (56, 34), (-56, 34)], 0, 3, STONE, 0xb9a27c, top=(25, 0xcfe0b0), solid=True)
    m.prism([(-46, -34), (46, -34), (46, 24), (-46, 24)], 3, 6.4, STONE, 0xc7b189, top=(STONE, 0xe6dcc6))
    for i in range(16): m.box(0, 36.4 - i * .8 + 3.4, 11, .85, 0, .4 * (i + 1), STONE, 0xe3d8c2)
    with m.at(0, 6.4, -4): _mosque(m, 56, 19, 11, W_, G, [(0, 8, 'onion'), (-17.5, 6.2, 'onion'), (17.5, 6.2, 'onion')], (14, 16.5), 3, minar=(2.1, 32, 3))
    for x in (-44, 44):
        for z in (-32, 22): m.chhatri(x, z, 6.4, 1.6, 8, W_)
    return m


def akbari():
    """Akbari Darwaza: the old gate over the street into Chowk. x across the street."""
    m = Model(); T, C = 0xe9cf9c, 0xf4e8cc; O, W, D, H = 8.6, 25, 8, 13.4
    for s in (-1, 1):
        x = s * (O / 2 + (W - O) / 4); w = (W - O) / 2
        m.box(x, 0, w, D, 0, H, PLASTER, T, solid=True, top=(STONE, 0xcdbb95))
        for f in (0, 180):
            with m.at(turn=f):
                q = x if f == 0 else -x
                m.arcade(q - w / 2, q + w / 2, D / 2 + .04, .2, 6.2, 1, PLASTER, T, 'cusp', .5, .78, .8, rim=C)
                m.arcade(q - w / 2, q + w / 2, D / 2 + .04, 6.6, H - .8, 2, PLASTER, T, 'cusp', .52, .72, .5, rim=C)
    # the arch over the road
    A = m.arch(O, 5.4, 3.6, kind='point', seg=16)
    for f in (0, 180):
        with m.at(turn=f):
            for (a, b), (c, d) in zip(A[1:-1], A[2:-1]): m.face([(a, b, D / 2), (c, d, D / 2), (c, H, D / 2), (a, H, D / 2)], PLASTER, T)
            for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b, D / 2 + .1), (c, d, D / 2 + .1), (c * 1.08, d + .4, D / 2 + .1), (a * 1.08, b + (.4 if b > .1 else 0), D / 2 + .1)], PLAIN, C)
            m.fish(-2.3, D / 2 + .12, 10.8, 1.2, 1, C); m.fish(2.3, D / 2 + .12, 10.8, 1.2, -1, C)
            m.kangura(-W / 2, W / 2, D / 2, H + .4, 1.3, 1.25, T)
    for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b, -D / 2), (c, d, -D / 2), (c, d, D / 2), (a, b, D / 2)], PLASTER, shade(T, .7))
    m.box(0, 0, O + .2, D, H - .05, H, PLASTER, T); m.cornice(W, D, H - .1, .6, .5, PLASTER, C)
    for x in (-W / 2 + 1.6, W / 2 - 1.6): m.chhatri(x, 0, H + .4, 1.7, 8, C)
    m.chhatri(0, 0, H + .4, 2.1, 8, C)
    return m


def _tomb(m, s, tint, trim, dome_r, ribs):
    """Two-tier domed tomb with corner chhatris (s = side of the lower tier)."""
    h1, h2 = s * .3, s * .22
    m.box(0, 0, s * 1.16, s * 1.16, 0, 1.4, STONE, 0xcdbd9d, solid=True); m.steps(s * .2, s * .58, 1.4, 5)
    y = 1.4
    m.box(0, 0, s - .4, s - .4, y, y + h1, STONE, tint, top=(STONE, 0xbfae8c))
    m.around(s, s, lambda w, z: m.arcade(-w / 2, w / 2, z, y, y + h1, 5, STONE, tint, 'cusp', .5, .7, .9, rim=trim))
    m.cornice(s, s, y + h1 - .1, .9, .5, STONE, trim); y += h1 + .4
    m.around(s, s, lambda w, z: m.arcade(-w / 2, w / 2, z, y, y + 1.5, round(w / 1.5), STONE, trim, 'round', .6, .7, .25, back=None))
    q = s * .7
    m.box(0, 0, q - .3, q - .3, y, y + h2, STONE, tint, top=(STONE, 0xbfae8c))
    m.around(q, q, lambda w, z: m.arcade(-w / 2, w / 2, z, y, y + h2, 5, STONE, tint, 'cusp', .5, .72, .5, rim=trim))
    m.cornice(q, q, y + h2 - .1, .7, .45, STONE, trim)
    for a in (-1, 1):
        for b in (-1, 1):
            m.minaret(a * s * .455, b * s * .455, y, s * .035, s * .17, 1, tint, STONE, top='round', band=trim)
            m.minaret(a * q * .47, b * q * .47, y + h2, s * .032, s * .1, 1, tint, STONE, top='round', band=trim)
    y += h2 + .3
    m.around(q, q, lambda w, z: m.arcade(-w / 2, w / 2, z, y, y + 1.3, round(w / 1.4), STONE, trim, 'round', .6, .7, .2, back=None))
    m.dome(dome_r, y, 'onion' if ribs else 'round', tint, STONE, 48 if ribs else 28, ribs, .45, .75, 0x6d5a35)


def saadat():
    """Tombs of Nawab Saadat Ali Khan and of his wife Khurshid Zadi (the smaller, sandier one)."""
    m = Model()
    _tomb(m, 31, 0xdccaa2, 0xeadcb9, 9.6, 24)
    with m.at(-44, 0, 32): _tomb(m, 15.5, 0xe0a56a, 0xecc08a, 4.9, 0)
    return m


def baradari():
    """Safed Baradari, Kaiserbagh: long white pavilion of arches."""
    m = Model(); W, D = 56, 34; T, C = 0xfaf7f0, 0xe9dfca
    m.box(0, 0, W + 6, D + 6, 0, 1.5, STONE, 0xe9e2d2, solid=True); m.steps(18, D / 2 + 3, 1.5, 5)
    m.box(0, 0, W - 6, D - 6, 1.5, 11, PLASTER, T, top=(STONE, 0xd9d0bc))
    def side(w, z):
        n = 11 if w > 40 else 7
        m.arcade(-w / 2, w / 2, z, 1.5, 9.4, n, PLASTER, T, 'cusp', .66, .8, 1.1, rim=C, flush=False)
        for i in range(n + 1): m.box(-w / 2 + w * i / n, z + .15, .5, .5, 1.5, 9.4, PLASTER, C)
        m.kangura(-w / 2, w / 2, z, 10.4, 1.1, 1.2, T)
    m.around(W, D, side); m.cornice(W, D, 9.4, 1.0, .8, PLASTER, C)
    m.box(0, 0, 24, 15, 11, 15.4, PLASTER, T); m.around(24, 15, lambda w, z: m.arcade(-w / 2, w / 2, z + .03, 11, 15.2, round(w / 3.4), PLASTER, T, 'cusp', .6, .76, .4, rim=C)); m.cornice(24, 15, 15.2, .6, .5, PLASTER, C)
    for x in (-1, 1):
        for z in (-1, 1): m.chhatri(x * (W / 2 - 2), z * (D / 2 - 2), 10.3, 2.2, 8, T); m.chhatri(x * 11, z * 6.4, 15.6, 1.3, 8, T)
    return m


def lakhi():
    """Kaiserbagh's Lakhi gate over the road: three stages of arches, mermaids and fish, kiosks on top. x across the road."""
    m = Model(); T, C, R = 0xeccb8a, 0xf6ead0, 0xc9583a; O, W, D = 11, 32, 9
    for s in (-1, 1):
        x, w = s * (O / 2 + (W - O) / 4), (W - O) / 2
        m.box(x, 0, w, D, 0, 12.6, PLASTER, T, solid=True)
        for f in (0, 180):
            with m.at(turn=f):
                q = x if f == 0 else -x
                m.arcade(q - w / 2, q + w / 2, D / 2 + .04, .2, 6.6, 1, PLASTER, T, 'cusp', .5, .8, 1.0, rim=C)
                m.arcade(q - w / 2, q + w / 2, D / 2 + .04, 7.2, 12, 3, PLASTER, T, 'round', .6, .76, .6, rim=C)
                for a in (-w / 2 + .3, w / 2 - .3): m.box(q + a, D / 2 + .25, .7, .6, 0, 12.6, PLASTER, C)
        m.box(x, 0, w * .62, D * .7, 12.9, 17.2, PLASTER, T)
        for f in (0, 180):
            with m.at(turn=f): q = x if f == 0 else -x; m.arcade(q - w * .31, q + w * .31, D * .35 + .04, 12.9, 17, 2, PLASTER, T, 'round', .62, .78, .5, rim=C)
        m.chhatri(x, 0, 17.3, 2.5, 8, C, 'round')
    A = m.arch(O, 5.6, 4.6, kind='round', seg=18); H = 12.6
    for f in (0, 180):
        with m.at(turn=f):
            for (a, b), (c, d) in zip(A[1:-1], A[2:-1]): m.face([(a, b, D / 2), (c, d, D / 2), (c, H, D / 2), (a, H, D / 2)], PLASTER, T)
            for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b, D / 2 + .12), (c, d, D / 2 + .12), (c * 1.1, d + .5, D / 2 + .12), (a * 1.1, b + (.5 if b > .1 else 0), D / 2 + .12)], PLAIN, C)
            m.fish(-3.6, D / 2 + .14, 11.1, 1.3, 1, C); m.fish(3.6, D / 2 + .14, 11.1, 1.3, -1, C)
            m.arcade(-O / 2, O / 2, D / 2, 13.2, 14.8, 7, PLASTER, C, 'round', .6, .7, .3, back=None)
    for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b, -D / 2), (c, d, -D / 2), (c, d, D / 2), (a, b, D / 2)], PLASTER, shade(T, .7))
    m.box(0, 0, O + .2, D, H - .05, H, PLASTER, T); m.cornice(W, D, H, .7, .6, PLASTER, C)
    m.box(0, 0, 5, 4, 13.2, 17, PLASTER, T); m.around(5, 4, lambda w, z: m.arcade(-w / 2, w / 2, z + .03, 13.2, 17, 1, PLASTER, T, 'cusp', .55, .75, .4, rim=C)); m.chhatri(0, 0, 17.1, 2.3, 8, C)
    return m


def sikandar():
    """Sikandar Bagh: the garden's gateway, a deep arch between open round towers, with a piece of garden wall."""
    m = Model(); T, C = 0xe6d3ab, 0xf3e8cf
    for s in (-1, 1):
        m.box(s * 7.4, 0, 6, 8, 0, 10.4, PLASTER, T, solid=True)
        for f in (0, 180):
            with m.at(turn=f):
                m.arcade(s * 7.4 - 3, s * 7.4 + 3, 4.04, .2, 4.8, 2, PLASTER, T, 'round', .56, .76, .7, rim=C); m.arcade(s * 7.4 - 3, s * 7.4 + 3, 4.04, 5.4, 9.8, 2, PLASTER, T, 'round', .56, .76, .6, rim=C)
        for z in (-3.4, 3.4):     # round corner towers, open at the top
            with m.at(s * 11.6, 0, z):
                m.lathe([(2.3, 0), (2.1, 4.9), (2.5, 5.1), (2.5, 5.5), (2, 5.6), (1.9, 10), (2.5, 10.2), (2.5, 10.8), (0, 10.8)], 12, PLASTER, T); m.chhatri(0, 0, 10.8, 2.1, 8, C, 'round')
                for i in range(6): a = TAU * i / 6; m.box(math.sin(a) * 2.12, math.cos(a) * 2.12, .9, .2, .4, 3.4, PLAIN, DARK)
        m.box(s * 24, -1, 21, .8, 0, 4.4, PLASTER, 0xe0b98c, top=(PLASTER, C), solid=True); m.kangura(s * 24 - 10.4, s * 24 + 10.4, -.6, 4.4, .9, 1.1, T)
    A = m.arch(8.8, 4.6, 3.8, kind='cusp')
    for f in (0, 180):
        with m.at(turn=f):
            for (a, b), (c, d) in zip(A[1:-1], A[2:-1]): m.face([(a, b, 4), (c, d, 4), (c, 11.4, 4), (a, 11.4, 4)], PLASTER, T)
            for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b, 4.1), (c, d, 4.1), (c * 1.09, d + .4, 4.1), (a * 1.09, b + (.4 if b > .1 else 0), 4.1)], PLAIN, C)
            m.fish(-1.9, 4.12, 9.9, 1.0, 1, C); m.fish(1.9, 4.12, 9.9, 1.0, -1, C)
    for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b, -4), (c, d, -4), (c, d, 4), (a, b, 4)], PLASTER, shade(T, .72))
    m.box(0, 0, 8.9, 8, 11.35, 11.4, PLASTER, T); m.cornice(20.8, 8, 10.6, .6, .5, PLASTER, C)
    # stepped pagoda-like top over the arch
    for i, (w, h) in enumerate([(9, 2.6), (6.4, 2.4), (3.8, 2)]):
        y = 11.4 + sum([2.9, 2.7, 2.3][:i]); m.box(0, 0, w, w * .7, y, y + h, PLASTER, T); m.around(w, w * .7, lambda ww, z: m.arcade(-ww / 2, ww / 2, z + .02, y, y + h, 3 - i, PLASTER, T, 'round', .56, .74, .3, rim=C)); m.cornice(w, w * .7, y + h - .1, .7, .4, PLASTER, C)
    m.finial(18.8, 3)
    m.solid([(-10.6, -4), (-4.3, -4), (-4.3, 4), (-10.6, 4)])
    return m


def martiniere():
    """La Martiniere (Constantia): the tiered palace with its crown tower, curved wings, and the tall lake column."""
    m = Model(); T, C, G = 0xefd9b0, 0xf8eed8, 0xe3c288
    m.box(0, 0, 176, 62, 0, .6, STONE, 0xe2d6bf)
    m.box(0, -4, 62, 36, .6, 12, PLASTER, T, top=(STONE, 0xd0c09c), solid=True)
    m.arcade(-31, 31, 14.05, .6, 11, 9, PLASTER, T, 'round', .56, .74, 1.6, rim=C)
    with m.at(turn=180): m.arcade(-31, 31, 22.05, .6, 11, 9, PLASTER, T, 'round', .5, .7, .8, rim=C)
    with m.at(0, 0, -4): m.cornice(62, 36, 11.2, .9, .8, PLASTER, C); m.around(62, 36, lambda w, z: m.arcade(-w / 2, w / 2, z, 12, 13.6, round(w / 1.8), PLASTER, C, 'round', .6, .7, .3, back=None))
    for i in range(10):
        with m.at(-31 + 62 * i / 9, 11.8, 14.2): m.box(0, 0, 1.0, 1.0, 0, 1.9, PLASTER, C); m.lathe([(.5, 1.9), (.32, 2.6), (.5, 3.3), (.25, 3.8), (.32, 4.2), (0, 4.6)], 8, PLASTER, C)   # statues
    # second and third tiers with corner turrets
    m.box(0, -6, 42, 24, 12, 19.4, PLASTER, T, top=(STONE, 0xd0c09c))
    with m.at(0, 0, -6):
        m.around(42, 24, lambda w, z: m.arcade(-w / 2, w / 2, z + .03, 12, 19, round(w / 5), PLASTER, T, 'round', .5, .72, .6, rim=C)); m.cornice(42, 24, 19, .8, .7, PLASTER, C)
        for a in (-1, 1):
            for b in (-1, 1): m.minaret(a * 20.6, b * 11.6, 12, 2.5, 12.5, 2, T, sides=12, top='round', band=C)
    for s in (-1, 1):
        for z in (10.5, -18.5):
            with m.at(s * 28, 0, z): m.lathe([(4, 0), (3.8, 11.8), (4.4, 12), (4.4, 13), (3.6, 13), (3.5, 17), (4.1, 17.2), (4.1, 18.2), (3.4, 18.2)], 16, PLASTER, T); m.dome(3.3, 18, 'low', C, PLASTER, 16, drum=.1, finial=.4)
        with m.at(s * 13, 19.6, 4.4): m.box(0, 0, 3.4, 2, 0, 2.2, PLASTER, C); m.lathe([(1.4, 2.2), (1.7, 3.4), (1.1, 4.6), (1.3, 5.4), (0, 6.2)], 10, PLASTER, T)       # the lions
    # crown tower: octagon stages under crossing arches
    with m.at(0, 0, -6):
        m.lathe([(9.2, 19.4), (9.2, 28.4), (10, 28.8), (10, 29.6), (8.4, 29.6), (8.4, 37), (9.2, 37.4), (9.2, 38.2), (0, 38.2)], 8, PLASTER, T)
        for i in range(8):
            with m.at(turn=45 * i + 22.5):
                for y, h, r in ((20.4, 7, 8.6), (30.4, 5.6, 7.85)): m.arcade(-2.4, 2.4, r, y, y + h, 1, PLASTER, C, 'round', .6, .76, .4)
        for i in range(4):
            with m.at(0, 38.2, 0, turn=45 * i):
                P = [(math.cos(math.pi * k / 14) * 7.6, math.sin(math.pi * k / 14) * 7.4) for k in range(15)]
                for (a, b), (c, d) in zip(P, P[1:]):
                    for z0, z1 in ((-.6, .6), (.6, -.6)): m.face([(a, b, z0), (c, d, z0), (c, d, z1), (a, b, z1)], PLASTER, C)
                    for z in (.6, -.6): m.face([(a, b, z), (c, d, z), (c * .86, d * .86, z), (a * .86, b * .86, z)], PLASTER, C)
        with m.at(0, 45.4): m.lathe([(1.6, 0), (1.6, .8), (.5, 1), (.12, 2), (.1, 12), (0, 12)], 8, PLASTER, C)
        m.face([(.1, 54, 0), (4.4, 54, 0), (4.4, 56.6, 0), (.1, 56.6, 0)], PLAIN, 0xe0912f)
    # long curved wings reaching forward
    for s in (-1, 1):
        n = 9
        pts = [(s * (34 + 52 * math.sin(math.pi / 2 * i / n)), -6 + 30 * (1 - math.cos(math.pi / 2 * i / n))) for i in range(n + 1)]
        for (a, b), (c, d) in zip(pts, pts[1:]):
            l = math.hypot(c - a, d - b); t = math.degrees(math.atan2(-(d - b) * s, (c - a) * s))
            with m.at((a + c) / 2, 0, (b + d) / 2, turn=t):
                m.box(0, -4.5, l + .8, 9, .6, 7.4, PLASTER, T, top=(STONE, 0xd0c09c), solid=True); m.arcade(-l / 2, l / 2, .05, .6, 7, 2, PLASTER, T, 'round', .58, .74, .8, rim=C); m.box(0, .1, l + .5, .7, 7, 7.7, PLASTER, C)
        with m.at(s * 86, 0, 26): m.lathe([(5, 0), (4.8, 8.4), (5.5, 8.6), (5.5, 9.6), (4.6, 9.6)], 16, PLASTER, T); m.dome(4.4, 9.4, 'low', C, PLASTER, 16, finial=.4); m.solid(circle(5, 8))
    m.steps(40, 16, .6, 3, .8)
    # the Laat: fluted column with a lantern, in front
    with m.at(0, 0, 62):
        m.box(0, 0, 15, 15, 0, 3.2, STONE, 0xe8dcc4, solid=True); m.box(0, 0, 7.6, 7.6, 3.2, 9.6, PLASTER, C); m.cornice(7.6, 7.6, 9.4, .6, .5, PLASTER, C); m.steps(5, 7.5, 3.2, 8, .5)
        m.lathe([(3, 9.8), (2.6, 10.6), (2.5, 11), (1.95, 37), (2.7, 38), (2.7, 38.8), (1.5, 38.8), (1.5, 41.4), (2, 41.6), (2, 42), (1.3, 42)], 24, PLASTER, 0xeadfcb, ribs=12, depth=.12); m.dome(1.4, 41.9, 'round', C, PLASTER, 12, finial=.6)
    return m


def dilkusha():
    """Dilkusha Kothi: ruins of the hunting lodge, brick shells and tall towers with broken tops."""
    m = Model(); B, S = 0xd8a07c, 0xe6d2ab
    m.box(0, 0, 46, 34, 0, 1.4, STONE, 0xb9a988, solid=True); m.steps(12, 17, 1.4, 5)
    def side(w, z):
        n = 5 if w > 30 else 3
        m.arcade(-w / 2, w / 2, z, 1.4, 8.6, n, PLASTER, B, 'round', .5, .74, 1.0, back=None, rim=S); m.arcade(-w / 2, w / 2, z, 8.9, 15, n, PLASTER, B, 'round', .48, .74, 1.0, back=None, rim=S)
        with m.at(turn=180): m.arcade(-w / 2, w / 2, -z + 1.0, 1.4, 8.6, n, PLASTER, shade(B, .8), 'round', .5, .74, .02, back=None); m.arcade(-w / 2, w / 2, -z + 1.0, 8.9, 15, n, PLASTER, shade(B, .8), 'round', .48, .74, .02, back=None)
        for i in range(n * 3):       # broken wall top
            h = [2.2, .6, 1.5, .3, 2.8, 1.1, .5][(i * 5 + n) % 7]; x = -w / 2 + w * (i + .5) / (n * 3); m.box(x, z - .5, w / (n * 3), 1, 15, 15 + h, PLASTER, B)
    m.around(34, 22, side)
    for x in (-1, 1):
        for z in (-1, 1):
            with m.at(x * 18, 0, z * 12):
                m.lathe([(3.4, 1.4), (3.2, 8.6), (3.7, 8.8), (3.7, 9.3), (3.1, 9.4), (2.9, 16), (3.4, 16.2), (3.4, 16.8), (2.7, 16.9), (2.5, 22)], 8, PLASTER, B)
                for i in range(8):
                    with m.at(turn=45 * i + 22.5):
                        for y in (3, 10.6, 17.8): m.box(0, 2.95 if y < 9 else 2.7 if y < 17 else 2.45, 1.0, .3, y, y + 2.6, PLAIN, 0x1d1613)
                if x * z > 0: m.lathe([(2.9, 22), (2.9, 22.6), (2.3, 22.7), (1.6, 25), (.5, 26.4), (0, 26.6)], 8, PLASTER, S)
                else: m.box(.9, 0, 1.2, 2.4, 22, 24.4, PLASTER, B)
    m.box(0, 0, 30, 1, 1.4, 11, PLASTER, shade(B, .9))
    return m


def kgmu():
    """King George's Medical University: long Indo-Saracenic front with domes over the middle and the ends."""
    m = Model(); T, C, R = 0xf0dfba, 0xfaf3e2, 0xb9472f; W, D = 128, 26
    m.box(0, 0, W + 6, D + 6, 0, 1.2, STONE, 0xd9ccb2); m.box(0, 0, W - 3, D - 3, 1.2, 14, PLASTER, T, top=(STONE, 0xcfc2a2), solid=True)
    def side(w, z):
        n = 26 if w > 50 else 5
        m.arcade(-w / 2, w / 2, z, 1.2, 7.2, n, PLASTER, T, 'cusp', .64, .78, 1.3, rim=C, flush=False); m.arcade(-w / 2, w / 2, z, 7.8, 13.4, n, PLASTER, T, 'cusp', .6, .76, 1.1, rim=C, flush=False)
        m.kangura(-w / 2, w / 2, z, 14.2, 1.1, 1.3, C)
    m.around(W, D, side); m.cornice(W, D, 7.2, .7, .5, PLASTER, C); m.cornice(W, D, 13.4, 1.1, .7, PLASTER, C)
    # middle portal and big dome
    with m.at(0, 0, 3):
        m.box(0, 0, 26, D + 2, 1.2, 20, PLASTER, T); m.arcade(-13, 13, D / 2 + 1.05, 1.2, 19.4, 3, PLASTER, T, 'cusp', .6, .74, 2.4, rim=C); m.cornice(26, D + 2, 19.4, 1, .8, PLASTER, C)
        for x in (-1, 1): m.minaret(x * 13, D / 2 + 1, 1.2, 1.9, 27, 4, T, band=C); m.chhatri(x * 9.5, D / 2 - 2, 20.2, 2.2, 8, C)
        m.dome(8.6, 20.2, 'onion', C, PLASTER, 36, 0, .6, .5)
    for s in (-1, 1):
        with m.at(s * (W / 2 - 8), 0, 1.4): m.box(0, 0, 16, D, 1.2, 17, PLASTER, T); m.arcade(-8, 8, D / 2 + .05, 1.2, 16.4, 2, PLASTER, T, 'cusp', .6, .74, 1.4, rim=C); m.cornice(16, D, 16.4, .9, .7, PLASTER, C); m.dome(5.6, 17.2, 'onion', C, PLASTER, 28, 0, .5, .5); [m.chhatri(a * 6.6, D / 2 - 1.6, 17.2, 1.5, 8, C) for a in (-1, 1)]
        for x in (28, 44): m.chhatri(s * x, D / 2 - 2, 14.2, 1.9, 8, C)
    m.steps(20, D / 2 + 4, 1.2, 4)
    return m


def resmain():
    """The Residency's main building: red brick shell with a tall verandah, a round bay and the octagonal flag tower."""
    m = Model(); B, D, P = 0xffc9a6, 0xd79c80, 0xe6cfa8
    m.box(0, 0, 36, 30, 0, .9, BRICK, D, solid=True); m.steps(8, 15, .9, 4)
    def side(w, z):
        n = 5 if w > 26 else 4
        m.arcade(-w / 2, w / 2, z, .9, 6.6, n, BRICK, B, 'round', .5, .72, 1.0, back=None, rim=P)
        with m.at(turn=180): m.arcade(-w / 2, w / 2, -z + 1.0, .9, 6.6, n, BRICK, D, 'round', .5, .72, .02, back=None)
        for i in range(n):          # the upper floor stands only in parts
            up = [1, 1, 0, 1, 0][(i + n) % 5]; a = -w / 2 + w * i / n; b = a + w / n
            if up:
                m.arcade(a, b, z, 6.8, 12, 1, BRICK, B, 'round', .46, .72, 1.0, back=None, rim=P)
                with m.at(turn=180): m.arcade(-b, -a, -z + 1.0, 6.8, 12, 1, BRICK, D, 'round', .46, .72, .02, back=None)
            for j in range(4):
                h = [1.6, .5, 1.1, .2, 2.1, .8, 1.4][(i * 4 + j + n) % 7]; y = 12 if up else 6.6
                m.box(a + (b - a) * (j + .5) / 4, z - .5, (b - a) / 4, 1, y, y + h, BRICK, B)
    m.around(28, 22, side)
    for i in range(6):              # what is left of the verandah columns
        h = [9.5, 9.5, 5.2, 9.5, 3.1, 7.4][i]; m.column(-12.5 + 5 * i, 13.6, .9, .9 + h, .55, PLASTER, P, 10)
    m.box(-10, 13.6, 6.2, 1.2, 10.4, 11.3, PLASTER, P)
    with m.at(-14, 0, 0): m.lathe([(4.6, .9), (4.6, 7.4), (4.9, 7.6), (4.9, 8), (4.4, 8), (4.4, 10.4)], 12, BRICK, B, a0=math.pi, a1=math.tau)
    with m.at(10.5, 0, -7.5):       # flag tower
        m.lathe([(4.1, .9), (3.9, 8), (4.4, 8.2), (4.4, 8.8), (3.7, 8.9), (3.5, 15.4), (4.0, 15.6), (4.0, 16.2), (3.3, 16.3), (3.1, 25.4), (3.7, 25.7), (3.7, 26.3), (0, 26.3)], 8, BRICK, B)
        for i in range(8):
            with m.at(turn=45 * i + 22.5):
                for y, r in ((3, 3.66), (10.4, 3.36), (18.8, 3.0)): m.box(0, r, 1.1, .3, y, y + 2.9, PLAIN, 0x1a1210)
                if i not in (2, 5): m.box(0, 3.1, 2.2, .5, 26.3, 27.5, BRICK, B)
        m.box(0, 0, .22, .22, 26.3, 35, PLAIN, 0xd8d8d4)
    m.box(-3, -1, 18, .9, .9, 7.6, BRICK, D)
    return m


SAFF, VERM, MARBLE = 0xf08a2c, 0xd8431f, 0xfaf6ec
HINDI_FONT = 'Kohinoor Devanagari'


def shikhara(m, w, h, y, tint=MARBLE, band=SAFF, flag=True):
    """The curved tower of a north Indian temple: square with stepped faces, leaning in, ribbed stone and gold kalash on top."""
    n = 9; k = lambda t: 1 - .74 * t ** 1.75
    for i in range(n):
        a, b = k(i / n) * w / 2, k((i + 1) / n) * w / 2; y0, y1 = y + h * i / n, y + h * (i + 1) / n
        for q, out, col in ((1, 0, tint), (.62, .09, tint), (.26, .16, band)):      # three layers on each face
            A, B = a * (1 + out), b * (1 + out)
            def side(_, __, A=A, B=B, q=q, a=a, b=b, col=col):
                m.face([(-a * q, y0, A), (a * q, y0, A), (b * q, y1 - h * .012, B), (-b * q, y1 - h * .012, B)], PLASTER, col)
                if q < 1:
                    for s in (-1, 1):
                        f = [(s * a * q, y0, a * .98), (s * a * q, y0, A), (s * b * q, y1, B), (s * b * q, y1, b * .98)]
                        m.face(f[::-1] if s > 0 else f, PLASTER, shade(col, .8))
            m.around(1, 1, side)
        m.box(0, 0, b * 2.12, b * 2.12, y1 - h * .016, y1, PLASTER, shade(tint, .9))
    r = k(1) * w / 2
    m.lathe([(r * .8, y + h), (r * .8, y + h * 1.02), (r * 1.5, y + h * 1.035), (r * 1.6, y + h * 1.06), (r * 1.4, y + h * 1.085), (0, y + h * 1.09)], 16, PLASTER, band, ribs=8, depth=.14)
    m.finial(y + h * 1.085, h * .17, GOLD)
    if flag:
        t = y + h * 1.24; m.box(r * .6, 0, .12, .12, y + h * 1.05, t + 1.2, PLAIN, 0xc9b27a)
        for f in ([(r * .6, t - .9, .02), (r * .6 + 3.2, t + .1, .02), (r * .6, t + 1.1, .02)], [(r * .6, t + 1.1, -.02), (r * .6 + 3.2, t + .1, -.02), (r * .6, t - .9, -.02)]): m.face(f, PLAIN, VERM)


def hanuman(m, y):
    """Standing figure of Hanuman ji, about 9 m tall, mace on the shoulder, the other hand raised in blessing."""
    B, D, G = 0xe2662a, 0xf4c430, GOLD
    ball = lambda x, yy, z, r, col, sy=1, gl=.1, sg=12: _ball(m, x, yy, z, r, col, sy, gl, sg)
    for s in (-1, 1):
        limb(m, (s * .75, y + .3, 0), (s * .7, y + 2.0, .08), .36, .46, B); limb(m, (s * .7, y + 2.0, .08), (s * .5, y + 4.0, 0), .48, .66, B)
        m.box(s * .75, .25, .62, 1.3, y, y + .34, PLAIN, B); ball(s * .75, y + .52, .05, .42, G, .35, .6, 10)
    with m.at(0, y, 0):
        m.lathe([(1.0, 2.75), (1.16, 3.1), (1.12, 4.1), (.98, 4.35)], 14, PLAIN, D, .1, ribs=14, depth=.08)          # dhoti
        m.lathe([(.98, 4.3), (1.04, 4.5), (.98, 4.62)], 14, PLAIN, G, .6)
        m.lathe([(.86, 4.6), (.98, 5.2), (1.24, 6.0), (1.2, 6.5), (.8, 6.85), (.42, 7.0), (.4, 7.25)], 14, PLAIN, B, .1)
    m.box(0, 1.0, .5, .2, y + 2.6, y + 4.3, PLAIN, VERM)
    for s in (-1, 1): ball(s * 1.32, y + 6.35, 0, .5, B); limb(m, (s * .55, y + 6.7, .75), (0, y + 5.4, 1.2), .1, .1, G, 6, .6)
    ball(0, y + 5.3, 1.22, .24, G, 1, .7, 8)
    limb(m, (-1.4, y + 6.3, 0), (-1.85, y + 5.0, .3), .4, .32, B); limb(m, (-1.85, y + 5.0, .3), (-1.55, y + 6.2, 1.15), .31, .24, B); ball(-1.5, y + 6.5, 1.22, .32, B, 1.25)
    limb(m, (1.4, y + 6.3, 0), (1.95, y + 5.0, .25), .4, .32, B); limb(m, (1.95, y + 5.0, .25), (1.6, y + 5.5, 1.1), .31, .25, B); ball(1.6, y + 5.55, 1.15, .32, B)
    limb(m, (1.5, y + 4.6, 1.35), (2.15, y + 8.1, -.1), .13, .13, G, 8, .6); ball(2.28, y + 8.75, -.35, .82, G, 1, .65); limb(m, (2.4, y + 9.4, -.6), (2.52, y + 10.0, -.8), .2, .02, G, 8, .6)
    ball(0, y + 7.85, .05, .72, B, 1.08); ball(0, y + 7.62, .56, .4, 0xf0854c, .8)
    for s in (-1, 1): ball(s * .27, y + 8.0, .66, .09, 0xfffaf0, 1, .3, 6); ball(s * .27, y + 8.0, .73, .05, 0x1a1210, 1, .4, 6); ball(s * .76, y + 7.8, 0, .2, G, 1.3, .6, 8)
    m.box(0, .74, .12, .06, y + 8.12, y + 8.42, PLAIN, 0xfff2e0)
    with m.at(0, y, 0): m.lathe([(.8, 8.15), (.86, 8.35), (.74, 8.5), (.66, 9.0), (.4, 9.5), (.16, 9.75), (.1, 10.1), (0, 10.25)], 12, PLAIN, G, .65)
    T = [(0, 3.4, -.9), (-1.2, 3.0, -1.9), (-2.3, 3.8, -2.1), (-2.7, 5.4, -1.8), (-2.4, 7.0, -1.4), (-1.9, 8.2, -1.2), (-2.3, 9.1, -1.1)]
    for i, (a, b) in enumerate(zip(T, T[1:])): limb(m, (a[0], y + a[1], a[2]), (b[0], y + b[1], b[2]), .24 - i * .022, .218 - i * .022, B, 7)


def _ball(m, x, y, z, r, col, sy, gl, sg):
    n = max(4, sg // 2)
    with m.at(x, y, z): m.lathe([(r * math.sin(math.pi * i / n), -r * sy * math.cos(math.pi * i / n)) for i in range(n + 1)], sg, PLAIN, col, gl)


def hmandir():
    """Hanuman Setu Mandir: white hall with saffron trim, three curved towers and Hanuman ji standing in front."""
    m = Model(); P = 1.5
    m.box(0, -4, 44, 30, 0, P, STONE, 0xe8dcc4, top=(PAVING, 0xffffff), solid=True)
    with m.at(5): m.steps(13, 11, P, 5, .5)
    for a, b in ((-22, -2), (12, 22)): m.arcade(a, b, 10.9, P, P + 1.1, round((b - a) / 1.6), PLASTER, MARBLE, 'round', .55, .7, .25, back=None); m.box((a + b) / 2, 10.75, b - a, .5, P + 1.1, P + 1.3, PLASTER, SAFF)
    with m.at(5):
        W, D, H = 26, 14, P + 7
        m.box(0, -1, W, D, P, H, PLASTER, MARBLE)
        m.arcade(-W / 2, W / 2, 6.05, P, H, 5, PLASTER, MARBLE, 'cusp', .62, .74, 1.1, rim=SAFF)
        for s in (-1, 1):
            with m.at(s * W / 2, 0, -1, turn=90 * s): m.arcade(-D / 2, D / 2, .05, P, H, 3, PLASTER, MARBLE, 'cusp', .5, .7, .5, rim=SAFF)
        with m.at(0, 0, -1):
            m.cornice(W, D + 1, H, .7, .5, PLASTER, SAFF); m.around(W, D + 1, lambda w, z: m.kangura(-w / 2, w / 2, z, H + .5, 1.0, 1.3, MARBLE))
        for x in (-W / 2 + 1.6, W / 2 - 1.6):
            m.chhatri(x, 4.6, H + .4, 1.5, 8, MARBLE, 'round'); m.chhatri(x, -6.6, H + .4, 1.5, 8, MARBLE, 'round')
        # the porch in the middle with the name over it
        m.box(0, 6.4, 8.6, 2.4, H - .6, H + 3.1, PLASTER, MARBLE); m.box(0, 7.72, 8, .3, H - .1, H + 2.7, PLAIN, VERM)
        for x in (-3.9, 3.9): m.column(x, 7.2, P, H - .6, .42, PLASTER, SAFF, 12)
        m.text('हनुमान सेतु मंदिर', 0, 7.86, H + 1.35, .82, 0xfff3cf, .12, font=HINDI_FONT); m.text('HANUMAN SETU MANDIR', 0, 7.86, H + .4, .4, 0xfff3cf, .1)
        with m.at(0, 0, 6.4): m.cornice(8.6, 2.4, H + 3.1, .4, .35, PLASTER, SAFF); m.dome(1.5, H + 3.4, 'round', MARBLE, PLASTER, 16)
        # the inner shrine and its towers
        m.box(0, -12.4, 11.5, 10.8, P, H + 3.6, PLASTER, MARBLE)
        with m.at(0, 0, -12.4): m.cornice(11.5, 10.8, H + 3.2, .5, .5, PLASTER, SAFF); shikhara(m, 10, 19, H + 3.7)
        for x in (-9, 9):
            m.box(x, -12.4, 6.4, 6.4, P, H + 1.2, PLASTER, MARBLE)
            with m.at(x, 0, -12.4): m.cornice(6.4, 6.4, H + .9, .35, .4, PLASTER, SAFF); shikhara(m, 5.6, 10.5, H + 1.3, flag=False)
    with m.at(-15, 0, 2.5):     # Hanuman ji on a lotus stand
        m.box(0, 0, 7.4, 7.4, P, P + 1.0, STONE, MARBLE); m.box(0, 0, 6, 6, P + 1, P + 3.4, PLASTER, MARBLE)
        with m.at(0, 0, 0): m.cornice(6, 6, P + 3.0, .4, .4, PLASTER, SAFF); m.lathe([(2.2, P + 3.4), (2.9, P + 3.9), (2.5, P + 4.2), (0, P + 4.2)], 24, PLAIN, 0xf3a7a0, .1, ribs=12, depth=.16)
        m.box(0, 3.04, 4.4, .1, P + 1.3, P + 2.7, PLAIN, VERM); m.text('जय हनुमान', 0, 3.1, P + 1.75, .62, 0xfff3cf, .08, font=HINDI_FONT)
        hanuman(m, P + 4.2)
    return m


def hset():
    """Hanuman Setu: the river faces of both roadways as stone arches, with footpath, railing, lamps, planted middle and name walls.
    The game's own low walls at the road edge (3.5 m from the middle of each roadway) stop the bikes; these parts wrap around them."""
    m = Model(); C, T = 0xeadfc8, 0xf4ecd8
    for (ax, az, bx, bz), out, s0, s1 in (((681, -739, 725, -525), 1, 81, 183), ((670, -738, 716, -523), -1, 83, 187)):
        l = math.hypot(bx - ax, bz - az); ux, uz = (bx - ax) / l, (bz - az) / l; s = (s0 + s1) / 2; L = (s1 - s0) / 2
        dx, dz = ax + ux * s - SETU[0], az + uz * s - SETU[1]; c, n = math.cos(SETU[2]), math.sin(SETU[2])
        with m.at(dx * c - dz * n, 0, dx * n + dz * c, turn=math.degrees(math.atan2(uz * out, -ux * out) - SETU[2])):
            m.arcade(-L, L, 5.4, -3.4, .15, 5, STONE, C, 'round', .84, .8, .8, back=(PLAIN, 0x33302a), rim=SAFF, flush=False)
            m.box(0, 4.6, 2 * L, 1.9, -.12, .16, STONE, C, top=(PAVING, 0xffffff))
            m.box(0, 3.55, 2 * L, .6, 0, 1.12, PLASTER, T); m.box(0, 3.55, 2 * L, .74, 1.12, 1.24, STONE, SAFF)
            m.box(0, -3.55, 2 * L, .6, 0, 1.12, PLASTER, T); m.box(0, -3.55, 2 * L, .74, 1.12, 1.24, STONE, SAFF)
            for k in range(5):
                a, b = -L + 2 * L * k / 5, -L + 2 * L * (k + 1) / 5
                for f in (0, 180):
                    with m.at((a + b) / 2, 0, 5.3 + (.12 if f == 0 else -.12), turn=f): m.arcade(-(b - a) / 2 + .6, (b - a) / 2 - .6, 0, .16, 1.15, 9, PLASTER, T, 'round', .56, .74, .24 if f == 0 else .02, back=None)
                m.box((a + b) / 2, 5.3, b - a - 1, .42, 1.15, 1.27, STONE, SAFF)
            for k in range(6):
                x = -L + 2 * L * k / 5; m.box(x, 5.45, 1.3, 1.2, -3.4, 1.5, STONE, T); m.box(x, 5.45, 1.6, 1.5, 1.5, 1.7, STONE, SAFF)
                if 0 < k < 5:       # lamp with two globes
                    m.box(x, 5.45, .16, .16, 1.7, 6, PLAIN, 0x2c3a35); m.box(x, 5.45, 1.7, .1, 5.7, 5.82, PLAIN, 0x2c3a35)
                    for q in (-.8, .8): _ball(m, x + q, 6.05, 5.45, .27, 0xfff4d6, 1, .8, 8)
            for e in (-1, 1):       # name wall at each end, looking at whoever drives up to the bridge
                m.box(e * (L + 1.2), 5.6, 1.7, 1.7, 0, 5, PLASTER, T, solid=True); m.box(e * (L + 1.2), 5.6, 1.9, 1.9, 3.9, 4.3, PLASTER, SAFF); m.chhatri(e * (L + 1.2), 5.6, 5, 1.05, 8, MARBLE, 'round')
                m.box(e * (L + 1.2), 9.6, .7, 6.6, 0, 3, PLASTER, T, solid=True); m.box(e * (L + 1.2), 9.6, .9, 6.7, 3, 3.2, STONE, SAFF)
                with m.at(e * (L + 1.56), 0, 9.6, turn=90 * e): m.box(0, 0, 6.1, .06, .5, 2.8, PLAIN, VERM); m.text('हनुमान सेतु', 0, .03, 1.65, .68, 0xfff3cf, .07, font=HINDI_FONT); m.text('HANUMAN SETU', 0, .03, .8, .43, 0xfff3cf, .07)
    with m.at(0, 0, 0): m.box(0, 0, 2.7, 101, .1, .7, STONE, C, top=(PLAIN, 0x5f8f3e))
    return m


SETU = (702.8, -607.0, .2068)
