"""Parts for building landmarks as code: walls with arches, domes, minarets, chhatris, glass fronts, letters.

A model is a list of flat quads and triangles in metres. x = right, y = up, z = towards the front
(the side people come from). Every point carries a texture layer of the game's atlas, a tint and a gloss.
"""
import base64, json, math, os

import numpy as np

# texture layers of data/color.jpg used here -> metres one picture covers
WINDOWS, GLASS, COLONIAL, PLASTER, STONE, BRICK, CONCRETE, PLAIN, PAVING = 2, 6, 15, 17, 18, 19, 29, 30, 23
SIZE = {0: 7.2, 1: 7.2, 2: 7.2, 5: 7.2, 6: 8.0, 15: 7.6, 16: 6.0, 17: 13.0, 18: 4.5, 19: 3.0, 20: 3.0, 22: 5.0, 23: 3.0, 25: 6.0, 29: 5.0, 30: 4.0}
TAU = math.tau


def rgb(h):
    return (h >> 16 & 255, h >> 8 & 255, h & 255)


class Model:
    def __init__(self):
        self.P, self.N, self.U, self.C, self.L, self.I = [], [], [], [], [], []
        self.solids = []        # outlines nothing can ride through (local metres)
        self.trees = []         # places for the game's own trees: x, z, size
        self.M = np.eye(4)      # current placing; use at() to move, turn and scale parts
        self.stack = []

    # ---- placing
    def at(self, x=0, y=0, z=0, turn=0, s=1):
        """with m.at(10, 0, 5, turn=90): ...   (turn in degrees, seen from above, anticlockwise)"""
        return _At(self, x, y, z, turn, s)

    def _w(self, p):
        return (self.M @ np.array([*p, 1.0]))[:3]

    # ---- faces
    def face(self, pts, layer=PLAIN, tint=0xffffff, gloss=0, uv=None, n=None):
        """A flat convex face, points anticlockwise as seen from its visible side."""
        w = [self._w(p) for p in pts]
        a = np.cross(w[1] - w[0], w[2] - w[0]) if len(w) == 3 else np.cross(w[2] - w[0], w[3] - w[1])
        l = np.linalg.norm(a)
        if l < 1e-7:
            return
        a = a / l
        if uv is None:          # texture laid in metres: along the wall and up, or flat on the ground
            k = SIZE.get(layer, 4.0)
            if abs(a[1]) < .75:
                t = np.array([a[2], 0, -a[0]]); t /= np.linalg.norm(t)
                uv = [(float(np.dot(p, t)) / k, p[1] / k) for p in w]
            else:
                uv = [(p[0] / k, p[2] / k) for p in w]
        b = len(self.P)
        for i, p in enumerate(w):
            nn = a
            if n is not None:
                nn = self.M[:3, :3] @ np.array(n[i]); nn = nn / (np.linalg.norm(nn) or 1)
            self.P.append(p); self.N.append(nn); self.U.append(uv[i]); self.C.append((*rgb(tint), int(gloss * 255))); self.L.append(layer)
        for i in range(1, len(w) - 1):
            self.I += [b, b + i, b + i + 1]

    def box(self, x, z, w, d, y0, y1, layer=PLAIN, tint=0xffffff, gloss=0, top=None, sides=True, solid=False, roof=True):
        """Box centred at x, z. top = (layer, tint) of the roof if it differs."""
        a, b, c, e = x - w / 2, x + w / 2, z - d / 2, z + d / 2
        if sides:
            self.face([(a, y0, e), (b, y0, e), (b, y1, e), (a, y1, e)], layer, tint, gloss)
            self.face([(b, y0, c), (a, y0, c), (a, y1, c), (b, y1, c)], layer, tint, gloss)
            self.face([(b, y0, e), (b, y0, c), (b, y1, c), (b, y1, e)], layer, tint, gloss)
            self.face([(a, y0, c), (a, y0, e), (a, y1, e), (a, y1, c)], layer, tint, gloss)
        if roof:
            tl, tt = top or (layer, tint)
            self.face([(a, y1, e), (b, y1, e), (b, y1, c), (a, y1, c)], tl, tt)
        if solid:
            self.solid([(a, c), (b, c), (b, e), (a, e)])

    def tree(self, x, z, size=.8):
        p = self._w((x, 0, z)); self.trees.append((float(p[0]), float(p[2]), size))

    def solid(self, pts):
        self.solids.append([tuple(float(v) for v in self._w((x, 0, z))[[0, 2]]) for x, z in pts])

    def prism(self, ring, y0, y1, layer=PLAIN, tint=0xffffff, gloss=0, top=None, solid=False, roof=True):
        """Walls up from any outline (list of x, z), with a roof."""
        ring = list(ring)
        if ring[0] == ring[-1]:
            ring.pop()
        if area(ring) > 0:
            ring.reverse()      # anticlockwise from above (z grows towards the viewer)
        for i, (x0, z0) in enumerate(ring):
            x1, z1 = ring[(i + 1) % len(ring)]
            self.face([(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)], layer, tint, gloss)
        if roof:
            tl, tt = top or (layer, tint)
            for t in ears(ring):
                self.face([(x, y1, z) for x, z in t], tl, tt)
        if solid:
            self.solid(ring)

    def lathe(self, prof, seg=24, layer=PLAIN, tint=0xffffff, gloss=0, ribs=0, depth=.06, a0=0, a1=TAU):
        """A turned shape: profile = [(radius, height), ...] from the bottom up. ribs = melon ribs."""
        r = lambda q, a: q * (1 - depth * (.5 - .5 * math.cos(ribs * a))) if ribs else q
        k = SIZE.get(layer, 4.0)
        for (r0, y0), (r1, y1) in zip(prof, prof[1:]):
            dr, dy = r1 - r0, y1 - y0
            l = math.hypot(dr, dy) or 1
            for i in range(seg):
                a, b = a0 + (a1 - a0) * i / seg, a0 + (a1 - a0) * (i + 1) / seg
                q = lambda R, t, y: (r(R, t) * math.sin(t), y, r(R, t) * math.cos(t))
                nn = lambda t: (math.sin(t) * dy / l, -dr / l, math.cos(t) * dy / l)
                R = max(r0, r1)
                u0, u1 = a * R / k, b * R / k
                if r0 < 1e-6:
                    self.face([(0, y0, 0), q(r1, b, y1), q(r1, a, y1)], layer, tint, gloss, [(u0, y0 / k), (u1, y1 / k), (u0, y1 / k)], [nn(a), nn(b), nn(a)])
                elif r1 < 1e-6:
                    self.face([q(r0, a, y0), q(r0, b, y0), (0, y1, 0)], layer, tint, gloss, [(u0, y0 / k), (u1, y0 / k), (u0, y1 / k)], [nn(a), nn(b), nn(a)])
                else:
                    self.face([q(r0, a, y0), q(r0, b, y0), q(r1, b, y1), q(r1, a, y1)], layer, tint, gloss,
                              [(u0, y0 / k), (u1, y0 / k), (u1, y1 / k), (u0, y1 / k)], [nn(a), nn(b), nn(b), nn(a)])

    # ---- Awadhi and Mughal parts
    def finial(self, y, h, tint=0xd9a53a):
        self.lathe([(h * .05, y), (h * .16, y + h * .12), (h * .05, y + h * .24), (h * .11, y + h * .4), (h * .035, y + h * .55), (h * .02, y + h * .85), (0, y + h)], 8, PLAIN, tint, .75)

    def dome(self, r, y, kind='onion', tint=0xf2ece0, layer=PLASTER, seg=28, ribs=0, drum=.25, finial=.45, gold=0xd9a53a, gloss=0):
        """kind: onion (bulging, pointed), round (half ball), low (wide and flat), pear (tall Awadhi)."""
        prof = {'onion': [(.92, 0), (1.03, .14), (1.08, .34), (1.05, .55), (.94, .76), (.75, .95), (.5, 1.11), (.26, 1.23), (.1, 1.33), (0, 1.42)],
                'pear': [(.9, 0), (1.02, .16), (1.07, .38), (1.03, .62), (.9, .86), (.7, 1.07), (.46, 1.25), (.24, 1.4), (.09, 1.54), (0, 1.68)],
                'round': [(1, 0), (.98, .18), (.92, .38), (.82, .57), (.68, .73), (.5, .87), (.28, .96), (0, 1)],
                'low': [(1, 0), (.97, .14), (.88, .3), (.74, .44), (.55, .55), (.33, .62), (.15, .655), (0, .665)]}[kind]
        d = drum * r
        if d:
            self.lathe([(r * .98, y), (r * .98, y + d * .8), (r * 1.05, y + d * .84), (r * 1.05, y + d)], seg, layer, tint)
        self.lathe([(a * r, y + d + b * r) for a, b in prof], seg, layer, tint, gloss, ribs)
        top = y + d + prof[-1][1] * r
        if finial:
            self.finial(top - r * .04, finial * r, gold)
        return top

    def chhatri(self, x, z, y, s=1.0, sides=8, tint=0xf2ece0, dome='onion', layer=PLASTER, gold=0xd9a53a):
        """Little open pavilion: base, pillars, sloping eave, dome. s = radius in metres."""
        with self.at(x, y, z):
            self.lathe([(s * 1.05, 0), (s * 1.05, s * .18), (0, s * .18)], sides, layer, tint)
            for i in range(sides):
                a = TAU * (i + .5) / sides
                self.box(math.sin(a) * s * .86, math.cos(a) * s * .86, s * .16, s * .16, s * .18, s * 1.45, layer, tint, roof=False)
            self.lathe([(s * .8, s * 1.42), (s * 1.38, s * 1.4), (s * 1.0, s * 1.66), (s * .86, s * 1.68)], sides, layer, tint)
            self.dome(s * .82, s * 1.66, dome, tint, layer, 12, drum=.08, finial=.7, gold=gold)

    def minaret(self, x, z, y, r, h, tiers=3, tint=0xf2ece0, layer=PLASTER, sides=8, top='onion', band=None, gold=0xd9a53a):
        band = tint if band is None else band
        with self.at(x, y, z):
            y0, R = 0, r
            for i in range(tiers):
                y1, R1 = h * (i + 1) / tiers, r * (1 - .28 * (i + 1) / tiers)
                self.lathe([(R * 1.12, y0), (R * 1.12, y0 + r * .3), (R, y0 + r * .34), (R1, y1 - r * .55)], sides, layer, tint)
                self.lathe([(R1, y1 - r * .55), (R1 * 1.5, y1 - r * .18), (R1 * 1.5, y1), (R1 * .9, y1)], sides, layer, band)
                y0, R = y1, R1
            self.chhatri(0, 0, h, R * 1.02, 8, tint, top, layer, gold)

    def arch(self, w, spring, rise, seg=12, kind='cusp'):
        """Points of an arch opening from left foot to right foot. kind: round, point, cusp (Awadhi scallops)."""
        out = [(-w / 2, 0)]
        cusps = 9 if w > 3.2 else 5
        n = (seg if w > 2 else 5) if kind != 'cusp' else cusps * 3      # small openings need fewer points
        for i in range(n + 1):
            t = i / n
            if kind == 'round':
                a = math.pi * (1 - t); out.append((math.cos(a) * w / 2, spring + math.sin(a) * rise))
            else:
                k = abs(2 * t - 1); x = (2 * t - 1) * w / 2
                y = spring + rise * (1 - k ** 2.1) ** .72 if k < 1 else spring
                if kind == 'cusp':
                    c = abs(math.sin(t * math.pi * cusps)); y -= rise * .1 * (1 - c) * (1 if 0 < i < n else 0)
                out.append((x, y))
        out.append((w / 2, 0))
        return out

    def arcade(self, x0, x1, z, y0, y1, n, layer=PLASTER, tint=0xf2ece0, kind='cusp', open_w=.62, open_h=.72, deep=.7, back=(PLAIN, 0x2a221c), rim=None, base=0, flush=True):
        """A wall from x0 to x1 facing +z with n arched openings; back = what is seen inside (None: see through).
        flush: a solid block stands right behind, so the wall comes forward a little instead of the openings going in."""
        if back and flush:
            deep = min(deep, .5); z += deep - .03
        bay = (x1 - x0) / n
        h = y1 - y0
        for i in range(n):
            cx, w, top = x0 + bay * (i + .5), bay * open_w, h * open_h
            rise = min(w * .55, top * .5)
            A = [(cx + a, y0 + base + b) for a, b in self.arch(w, top - base - rise, rise, kind=kind)]
            l, r = x0 + bay * i, x0 + bay * (i + 1)
            f = lambda pts: self.face([(p, q, z) for p, q in pts], layer, tint)
            f([(l, y0), (A[0][0], y0), (A[0][0], A[1][1]), (l, A[1][1])]); f([(A[-1][0], y0), (r, y0), (r, A[-2][1]), (A[-1][0], A[-2][1])])
            f([(l, A[1][1]), (A[1][0], A[1][1]), (A[1][0], y1), (l, y1)]); f([(A[-2][0], A[-2][1]), (r, A[-2][1]), (r, y1), (A[-2][0], y1)])
            if base:
                f([(A[0][0], y0), (A[-1][0], y0), (A[-1][0], y0 + base), (A[0][0], y0 + base)])
            for (a, b), (c, d) in zip(A[1:-1], A[2:-1]):
                f([(a, b), (c, d), (c, y1), (a, y1)])
            for (a, b), (c, d) in zip(A, A[1:]):       # the thickness of the wall inside the opening
                self.face([(a, b, z - deep), (c, d, z - deep), (c, d, z), (a, b, z)], layer, shade(tint, .82))
            if back:
                xs = [a for a, _ in A]
                self.face([(min(xs), y0 + base, z - deep), (max(xs), y0 + base, z - deep), (max(xs), y0 + top + .02, z - deep), (min(xs), y0 + top + .02, z - deep)], *back)
            if rim:
                rw = min(.28, bay * .05)
                for (a, b), (c, d) in zip(A, A[1:]):
                    cxm = (a + c) / 2 - cx; up = rw if b > y0 + base + .1 else 0
                    s = lambda p: rw * (1 if p > cx else -1)
                    self.face([(a, b, z + .06), (c, d, z + .06), (c + s(c) * .8, d + up, z + .06), (a + s(a) * .8, b + up, z + .06)], PLAIN, rim)

    def around(self, w, d, fn):
        """Do the same on all four sides of a w x d block; fn(width, distance of the side from the middle)."""
        for k, (a, b) in enumerate([(w, d), (d, w), (w, d), (d, w)]):
            with self.at(turn=90 * k):
                fn(a, b / 2)

    def kangura(self, x0, x1, z, y, h=.9, step=1.1, tint=0xf2ece0, layer=PLASTER):
        """Row of leaf-shaped battlements along the top of a wall facing +z (seen from both sides)."""
        n = max(1, round((x1 - x0) / step)); w = (x1 - x0) / n
        for i in range(n):
            c = x0 + w * (i + .5)
            p = [(c - w * .42, y), (c + w * .42, y), (c + w * .42, y + h * .5), (c, y + h), (c - w * .42, y + h * .5)]
            self.face([(a, b, z) for a, b in p], layer, tint)
            self.face([(a, b, z - .02) for a, b in p[::-1]], layer, tint)

    def cornice(self, w, d, y, out=.5, h=.45, layer=PLASTER, tint=0xf2ece0):
        """A band sticking out all around a w x d block."""
        def side(a, z):
            self.face([(-a / 2 - out, y, z + out), (a / 2 + out, y, z + out), (a / 2 + out, y + h, z + out), (-a / 2 - out, y + h, z + out)], layer, tint)
            self.face([(-a / 2, y - h * .6, z), (a / 2, y - h * .6, z), (a / 2 + out, y, z + out), (-a / 2 - out, y, z + out)], layer, shade(tint, .85))
            self.face([(-a / 2 - out, y + h, z + out), (a / 2 + out, y + h, z + out), (a / 2, y + h, z), (-a / 2, y + h, z)], layer, tint)
        self.around(w, d, side)

    def steps(self, w, z, y1, n=6, run=.4, layer=STONE, tint=0xe9e0d0):
        """Stairs going up away from the viewer; the top step ends at z."""
        for i in range(n):
            h = y1 * (i + 1) / n
            self.box(0, z + run * (n - i - .5), w, run, 0, h, layer, tint)

    def column(self, x, z, y0, y1, r=.4, layer=PLASTER, tint=0xf2ece0, seg=10):
        with self.at(x, 0, z):
            h = y1 - y0
            self.box(0, 0, r * 2.7, r * 2.7, y0, y0 + r * .6, layer, tint)
            self.lathe([(r * 1.15, y0 + r * .6), (r, y0 + r * .9), (r * .86, y1 - r * 1.1), (r * 1.2, y1 - r * .7)], seg, layer, tint)
            self.box(0, 0, r * 2.7, r * 2.7, y1 - r * .7, y1, layer, tint)

    def fish(self, x, z, y, s=1.0, flip=1, tint=0xe9dcc0):
        """One fish of the Awadh crest, lying on a wall facing +z."""
        b = [(-1, 0), (-.7, -.2), (-.2, -.3), (.35, -.24), (.8, -.04), (1.25, -.38), (1.12, .05), (1.3, .45), (.78, .1), (.35, .3), (-.2, .36), (-.7, .24)]
        pts = [(x + a * s * flip, y + c * s) for a, c in b]
        for t in ears([(p, -q) for p, q in pts]):
            t = [(p, -q, z) for p, q in t]
            if (t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) - (t[1][1] - t[0][1]) * (t[2][0] - t[0][0]) < 0:
                t.reverse()
            self.face(t, PLAIN, tint)

    def text(self, s, x, z, y, h, tint=0xffffff, deep=.35, bold=True, font=None, layer=PLAIN, gloss=.2, align='c'):
        """Raised letters facing +z. h = height of a capital in metres."""
        from matplotlib.font_manager import FontProperties
        from matplotlib.textpath import TextPath
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        import mapbox_earcut as ec
        tp = TextPath((0, 0), s, size=1, prop=FontProperties(family=font or 'DejaVu Sans', weight='bold' if bold else 'normal'))
        polys = sorted((Polygon(q) for q in tp.to_polygons() if len(q) > 3), key=lambda q: -q.area)
        way = polys[0].exterior.is_ccw          # holes run the other way round; joined Hindi letters overlap a little
        shape = unary_union([q.buffer(0) for q in polys if q.exterior.is_ccw == way]).difference(unary_union([q.buffer(0) for q in polys if q.exterior.is_ccw != way]))
        k = h / .73
        a, _, b, _ = shape.bounds
        off = {'c': (a + b) / 2, 'l': a, 'r': b}[align]
        shape = shape.simplify(.012)
        for g in (shape.geoms if hasattr(shape, 'geoms') else [shape]):
            rings = [list(g.exterior.coords)[:-1]] + [list(r.coords)[:-1] for r in g.interiors]
            V = np.array([p for r in rings for p in r], dtype=np.float64)
            T = ec.triangulate_float64(V, np.cumsum([len(r) for r in rings]).astype(np.uint32)).reshape(-1, 3)
            q = lambda i: (x + (V[i][0] - off) * k, y + V[i][1] * k)
            for t in T:
                f = [q(i) for i in t]
                if (f[1][0] - f[0][0]) * (f[2][1] - f[0][1]) - (f[1][1] - f[0][1]) * (f[2][0] - f[0][0]) < 0:
                    f.reverse()
                self.face([(p, r, z + deep) for p, r in f], layer, tint, gloss)
            if deep > .05:
                for r in rings:
                    for (p0, p1), (r0, r1) in zip(r, r[1:] + r[:1]):
                        A, B = (x + (p0 - off) * k, y + p1 * k), (x + (r0 - off) * k, y + r1 * k)
                        self.face([(A[0], A[1], z), (B[0], B[1], z), (B[0], B[1], z + deep), (A[0], A[1], z + deep)], layer, shade(tint, .7))

    # ---- out
    def tris(self):
        return len(self.I) // 3

    def save(self, path, x, z, h):
        """Same format as Ricky's landmark files (data/lm_*.json). h = heading: 0 looks to +z (south)."""
        P, N, U = np.array(self.P), np.array(self.N), np.array(self.U)
        # equal points become one
        key = np.concatenate([np.round(P * 200), np.round(N * 60), np.round(U * 500), np.array(self.C), np.array(self.L)[:, None]], 1).astype(np.int64)
        _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
        inv = inv.reshape(-1)
        P, N, U, C, L = P[first], N[first], U[first], np.array(self.C)[first], np.array(self.L)[first]
        I = inv[np.array(self.I)]
        q = float(min(400, math.floor(32000 / np.abs(P).max())))
        uq = float(min(4096, math.floor(32000 / max(1, np.abs(U).max()))))
        b = lambda a, t: base64.b64encode(np.asarray(a).astype(t).tobytes()).decode()
        n = len(P)
        e = dict(n=n, t=len(I) // 3, q=q, uq=uq, x=round(x, 2), z=round(z, 2), h=round(h, 5), sol=[], p=b(np.round(P * q), '<i2'), N=b(np.round(N * 127), 'i1'),
                 u=b(np.round(U * uq), '<i2'), c=b(C, 'u1'), l=b(L, 'u1'), i=b(I, '<u4' if n > 65535 else '<u2'))
        with open(path, 'w') as f:
            json.dump(e, f, separators=(',', ':'))
        return n


class _At:
    def __init__(self, m, x, y, z, turn, s):
        self.m = m; a = math.radians(turn); c, n = math.cos(a) * s, math.sin(a) * s
        self.T = np.array([[c, 0, n, x], [0, s, 0, y], [-n, 0, c, z], [0, 0, 0, 1.0]])

    def __enter__(self):
        self.m.stack.append(self.m.M); self.m.M = self.m.M @ self.T; return self.m

    def __exit__(self, *a):
        self.m.M = self.m.stack.pop()


def limb(m, a, b, r0, r1, tint, seg=8, gloss=.1):
    """A round bar from point a to point b, thicker at one end if asked."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; d /= np.linalg.norm(d)
    u = np.cross(d, (0, 0, 1) if abs(d[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(d, u)
    p = lambda c, r, t: tuple(c + (u * math.cos(t) + v * math.sin(t)) * r)
    nn = lambda t: tuple(u * math.cos(t) + v * math.sin(t))
    for i in range(seg):
        s, t = TAU * i / seg, TAU * (i + 1) / seg
        m.face([p(a, r0, s), p(a, r0, t), p(b, r1, t), p(b, r1, s)], PLAIN, tint, gloss, n=[nn(s), nn(t), nn(t), nn(s)])


def shade(t, k):
    return sum(min(255, int((t >> s & 255) * k)) << s for s in (16, 8, 0))


def area(r):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(r, r[1:] + r[:1])) / 2


def ears(ring):
    """Triangles of any simple outline, each anticlockwise seen from above (y up, z towards the viewer)."""
    import mapbox_earcut as ec
    V = np.array(ring, dtype=np.float64)
    out = []
    for t in ec.triangulate_float64(V, np.array([len(V)], dtype=np.uint32)).reshape(-1, 3):
        t = [tuple(V[i]) for i in t]
        out.append(t[::-1] if area(t) > 0 else t)
    return out


def circle(r, n=32, x=0, z=0, a0=0, a1=TAU):
    return [(x + math.sin(a0 + (a1 - a0) * i / n) * r, z + math.cos(a0 + (a1 - a0) * i / n) * r) for i in range(n + (0 if a1 - a0 >= TAU - 1e-6 else 1))]
