"""Positions of the Moon and planets for every Babylonian month between two years, seen from Babylon.

Swiss Ephemeris through pyswisseph, with its built-in Moshier ephemeris (no data files needed), topocentric.
Month begin: evening of first crescent visibility, Yallop's q test with threshold q > -0.10.
Longitudes and latitudes are ecliptic of date, in degrees. All dates are Julian; years are astronomical (-330 = 331 BC).
"""
import math
from multiprocessing import Pool

import numpy as np
import swisseph as swe

LON, LAT = 44.4209, 32.5363          # Babylon
BODIES = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn"]
_IDS = [swe.SUN, swe.MOON, swe.MERCURY, swe.VENUS, swe.MARS, swe.JUPITER, swe.SATURN]
TOPO = swe.FLG_MOSEPH | swe.FLG_TOPOCTR
GEO = swe.FLG_MOSEPH
swe.set_topo(LON, LAT, 30)


def altitude(jd, body=swe.SUN):
    ra, dec = swe.calc_ut(jd, body, TOPO | swe.FLG_EQUATORIAL)[0][:2]
    ha = math.radians((swe.sidtime(jd) * 15 + LON) % 360 - ra)
    d, p = math.radians(dec), math.radians(LAT)
    return math.degrees(math.asin(math.sin(p) * math.sin(d) + math.cos(p) * math.cos(d) * math.cos(ha)))


def crossing(body, t0, t1, h):
    """Time between t0 and t1 when the body passes altitude h (bisection)."""
    a = altitude(t0, body) - h
    for _ in range(40):
        m = (t0 + t1) / 2
        b = altitude(m, body) - h
        if (a < 0) == (b < 0):
            t0, a = m, b
        else:
            t1 = m
        if t1 - t0 < 1e-5:
            break
    return (t0 + t1) / 2


def sunset(jd_noon):
    return crossing(swe.SUN, jd_noon, jd_noon + .5, -0.833)


def sunrise(jd_midnight):
    return crossing(swe.SUN, jd_midnight, jd_midnight + .5, -0.833)


def local_noon(jd):
    return math.floor(jd - 0.5 + LON / 360) + 1.0 - LON / 360


def new_moons(j0, j1):
    out, t = [], j0
    while t < j1:
        e = (swe.calc_ut(t, swe.MOON, GEO)[0][0] - swe.calc_ut(t, swe.SUN, GEO)[0][0]) % 360
        t2 = t + (360 - e) / 12.19
        for _ in range(12):
            d = (swe.calc_ut(t2, swe.MOON, GEO)[0][0] - swe.calc_ut(t2, swe.SUN, GEO)[0][0] + 180) % 360 - 180
            t2 -= d / 12.19
            if abs(d) < 1e-5:
                break
        out.append(t2)
        t = t2 + 20
    return out


def first_evening(nm):
    """Local noon of the day on whose evening the new crescent is first visible."""
    n = local_noon(nm)
    for k in range(-1, 5):
        ss = sunset(n + k)
        if ss < nm:
            continue
        am = altitude(ss, swe.MOON)
        if am <= 0:
            continue
        lag = max(0, am / (15 * math.cos(math.radians(LAT)))) / 24
        best = ss + 4 / 9 * lag
        s = swe.calc_ut(best, swe.SUN, GEO)[0]
        m = swe.calc_ut(best, swe.MOON, GEO)[0]
        arcl = math.acos(math.cos(math.radians(m[1])) * math.cos(math.radians(m[0] - s[0])))
        arcv = altitude(best, swe.MOON) - altitude(best)
        sd = math.degrees(math.asin(1737.4 / (m[2] * 149597870.7))) * 60
        w = sd * (1 - math.cos(arcl))
        q = (arcv - (11.8371 - 6.3226 * w + .7319 * w * w - .1018 * w ** 3)) / 10
        if q > -0.10:
            return n + k
    return n + 3


def month(nm):
    """One month: positions[32 nights][evening, morning][7 bodies][lon, lat]; intervals[32][GE6, na] in time degrees."""
    n1 = first_evening(nm)
    pos = np.full((32, 2, 7, 2), np.nan)
    interval = np.full((32, 2), np.nan)
    for d in range(32):                       # night d+1 begins on the evening of n1+d
        ss = sunset(n1 + d)
        sr = sunrise(ss + 0.25)
        for h, t in ((0, ss + 1.2 / 24), (1, sr - 1.3 / 24)):   # first and last part of the night
            for i, b in enumerate(_IDS):
                x = swe.calc_ut(t, b, TOPO)[0]
                pos[d, h, i] = x[0], x[1]
        if 11 <= d + 1 <= 17:
            if altitude(ss, swe.MOON) < -0.3:                    # GE6: sunset to moonrise
                interval[d, 0] = (crossing(swe.MOON, ss, ss + .25, -0.3) - ss) * 360
            else:
                interval[d, 0] = -(ss - crossing(swe.MOON, ss - .25, ss, -0.3)) * 360
            interval[d, 1] = (crossing(swe.MOON, sr - .25, sr + .25, -0.3) - sr) * 360   # na: sunrise to moonset
    y, m, dd, _ = swe.revjul(n1, swe.JUL_CAL)
    return n1, "%d-%02d-%02d" % (y, m, dd), pos, interval


def build(year0, year1, procs):
    nms = new_moons(swe.julday(year0, 1, 1, 0, swe.JUL_CAL), swe.julday(year1, 1, 1, 0, swe.JUL_CAL))
    with Pool(procs) as p:
        r = p.map(month, nms, chunksize=40)
    return dict(jd=np.array([x[0] for x in r]), label=np.array([x[1] for x in r]),
                pos=np.array([x[2] for x in r]), interval=np.array([x[3] for x in r]))
