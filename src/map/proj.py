"""Game x/z <-> real latitude/longitude for Awadh Undercity.

The game world is in real metres at 1:1 scale: x points east, z points south.
Game point (0, 0) is LAT0, LON0 (near Kaiserbagh). A best fit over nine landmarks
against OpenStreetMap (22 Dec 2026) gave scale 1.002 and rotation -0.2 degrees,
so plain east/north metres from this origin are used.

Run `python3 src/map/proj.py` to print the map box and check the landmarks.
"""
import math

LAT0 = 26.85301
LON0 = 80.92999
KX = 111320.0 * math.cos(math.radians(26.855))  # metres per degree of longitude here
KZ = 110574.0                                   # metres per degree of latitude here

# Tiles are 200 m. The core box from Ricky's city.json starts at (-2640, -2500);
# the big box is grown by whole tiles so old tile keys only shift by a fixed offset.
TILE = 200
CORE = dict(x0=-2640, z0=-2500, nx=26, nz=25)
BOX = dict(x0=CORE['x0'] - 32 * TILE, z0=CORE['z0'] - 43 * TILE, nx=109, nz=116)
# The box reaches Dubagga (west), Chinhat / Gomti Nagar Extension (east),
# IIM Lucknow / Jankipuram Extension (north) and Amausi airport / Telibagh (south).


def to_game(lat, lon):
    """Real latitude/longitude -> game (x, z) in metres."""
    return (lon - LON0) * KX, -(lat - LAT0) * KZ


def to_ll(x, z):
    """Game (x, z) -> real (lat, lon)."""
    return LAT0 - z / KZ, LON0 + x / KX


def box_xz(b=BOX):
    return b['x0'], b['z0'], b['x0'] + b['nx'] * TILE, b['z0'] + b['nz'] * TILE


def box_ll(b=BOX):
    """(south, west, north, east) for Overpass queries."""
    x0, z0, x1, z1 = box_xz(b)
    s, w = to_ll(x0, z1)
    n, e = to_ll(x1, z0)
    return s, w, n, e


# Game positions from game.js LMN against OSM (checked 22 Dec 2026).
CHECK = {
    'Rumi Darwaza': ((-1768, -2013), (26.87122, 80.91298)),
    'Bara Imambara': ((-1714, -1727), (26.86861, 80.91267)),
    'Husainabad Clock Tower': ((-2184, -2323), (26.87400, 80.90801)),
    'Chhota Imambara': ((-2574, -2238), (26.87373, 80.90439)),
    'Residency': ((-390, -880), (26.86162, 80.92563)),
    'Chhatar Manzil': ((238, -629), (26.85869, 80.93239)),
    'St Joseph Cathedral': ((1262, 300), (26.85035, 80.94267)),
    'Vidhan Sabha': ((1423, 1050), (26.84375, 80.94402)),
    'Charbagh Station': ((-616, 2419), (26.83102, 80.92381)),
}

if __name__ == '__main__':
    x0, z0, x1, z1 = box_xz()
    print(f'box  x {x0}..{x1}  z {z0}..{z1}  ({(x1 - x0) / 1000:.1f} x {(z1 - z0) / 1000:.1f} km, '
          f'{BOX["nx"] * BOX["nz"]} tiles)')
    print('box  south,west,north,east = %.5f,%.5f,%.5f,%.5f' % box_ll())
    worst = 0
    for name, ((gx, gz), (lat, lon)) in CHECK.items():
        x, z = to_game(lat, lon)
        d = math.hypot(x - gx, z - gz)
        worst = max(worst, d)
        print(f'  {name:24s} off by {d:5.0f} m')
    assert worst < 120, 'projection no longer matches the game'
    print('ok')
