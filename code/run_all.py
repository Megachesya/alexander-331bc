#!/usr/bin/env python3
"""Which month do BM 35112 + 35124 and BM 37037 + 37109 describe?   Usage: python run_all.py [--procs N]

Reads ../data/entries.csv and ../data/stars.csv, compares the entries with every month from 652 to 30 BC,
prints all numbers quoted in the article and writes tables to ../data/results/. Two to five minutes on four cores.
"""
import argparse
import csv
import itertools
import os

import erfa
import numpy as np

import babsky

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
OUT = os.path.join(DATA, "results")
CUBIT = 2.2        # degrees in one cubit
CAP = 16.0         # no single entry may cost more than this (4 sigma)
ap = argparse.ArgumentParser()
ap.add_argument("--procs", type=int, default=4)
ap.add_argument("--trials", type=int, default=600, help="random skies in the background test")
args = ap.parse_args()
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- sky
cache = os.path.join(HERE, "sky_cache.npz")
if not os.path.exists(cache):
    np.savez_compressed(cache, **babsky.build(-651, -29, args.procs))
Z = np.load(cache)
JD, LABEL, POS, IVAL = Z["jd"], [str(x) for x in Z["label"]], Z["pos"], Z["interval"]
NM = len(JD)
YEAR = np.array([int(x.rsplit("-", 2)[0]) for x in LABEL])


def star_track(r):
    """Ecliptic longitude and latitude of date for each month, with proper motion and long-term precession."""
    ra, de = np.radians(float(r["ra_j2000_deg"])), np.radians(float(r["dec_j2000_deg"]))
    out = np.zeros((NM, 2))
    for i in range(NM):
        epoch = 2000 + (JD[i] - 2451545) / 365.25
        a = ra + np.radians(float(r["pm_ra_cosdec_mas_yr"]) / 3.6e6 / np.cos(de)) * (epoch - 2000)
        d = de + np.radians(float(r["pm_dec_mas_yr"]) / 3.6e6) * (epoch - 2000)
        e = erfa.ltecm(epoch) @ np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
        out[i] = np.degrees(np.arctan2(e[1], e[0])) % 360, np.degrees(np.arcsin(e[2]))
    return out


STARS = {r["star"]: star_track(r) for r in csv.DictReader(open(os.path.join(DATA, "stars.csv"), encoding="utf8"))}
ENTRIES = list(csv.DictReader(open(os.path.join(DATA, "entries.csv"), encoding="utf8")))
num = lambda s: float(s) if s not in ("", None) else None


def offset(m0, night, part, body, ref, pos=None, stars=None):
    """Moving body minus reference, in cubits (longitude, latitude), for all months shifted by m0."""
    pos = POS if pos is None else pos
    stars = STARS if stars is None else stars
    ix = np.clip(np.arange(NM) + m0, 0, NM - 1)
    a = pos[ix, night - 1, part, babsky.BODIES.index(body)]
    b = pos[ix, night - 1, part, babsky.BODIES.index(ref)] if ref in babsky.BODIES else stars[ref][ix]
    return ((a[:, 0] - b[:, 0] + 180) % 360 - 180) / CUBIT, (a[:, 1] - b[:, 1]) / CUBIT


PARTS = {"evening": (0,), "morning": (1,), "either": (0, 1)}


def misfit(e, body=None, pos=None, stars=None, ival=None, night_shift=0, detail=None):
    """Squared misfit of one entry for every month, in units of sigma, capped. detail=month index: best night and offset."""
    m0, n0, n1 = int(e["month_offset"]), int(e["night_from"]), int(e["night_to"])
    if e["part_of_night"] in ("sunset", "sunrise"):
        iv = IVAL if ival is None else ival
        col, target, sig = (0 if e["part_of_night"] == "sunset" else 1), float(e["recorded_value"]), float(e["sigma"].split()[0])
        ix = np.clip(np.arange(NM) + m0, 0, NM - 1)
        v = np.array([iv[ix, n - 1 + night_shift, col] for n in range(n0, n1 + 1)])
        c = ((v - target) / sig) ** 2
        if detail is not None:
            k = int(np.nanargmin(c[:, detail]))
            return n0 + k, "", float(v[k, detail]), None
        return np.nan_to_num(np.minimum(np.nanmin(np.where(np.isnan(c), np.inf, c), axis=0), CAP), nan=CAP)
    x0, y0, free, sig = num(e["dlon_cubits"]), num(e["dlat_cubits"]), num(e["free_window_cubits"]) or 2.0, float(e["sigma"])
    best, info = np.full(NM, np.inf), None
    for sign in ((1,) if e["sign_known"] == "yes" else (1, -1)):
        for n in range(n0, n1 + 1):
            for h in PARTS[e["part_of_night"]]:
                x, y = offset(m0, n + night_shift, h, body or e["moving_body"], e["reference"], pos, stars)
                cx = ((x - x0) / sig) ** 2 if x0 is not None else (np.maximum(0, abs(x) - free) / sig) ** 2
                cy = ((y - sign * y0) / sig) ** 2 if y0 is not None else 0
                c = cx + cy
                if detail is not None and (info is None or c[detail] < info[0]):
                    info = (c[detail], n, "em"[h], float(x[detail]), float(y[detail]))
                best = np.fmin(best, c)
    if detail is not None:
        return info[1:]
    return np.minimum(best, CAP)


FIT = [e for e in ENTRIES if e["used_in_fit"] == "yes"]
M = {e["entry_id"]: misfit(e) for e in FIT}
T = LABEL.index("-330-08-09")


def bc(label):
    y, m, d = label.rsplit("-", 2)
    return "%d BC %s-%s" % (1 - int(y), m, d)


def ranking(title, ids, k=6, mask=None):
    s = sum(M[i] for i in ids)
    o = [m for m in np.argsort(s, kind="stable") if mask is None or mask[m]]
    print("\n%s  [%s]" % (title, " ".join(ids)))
    for r, m in enumerate(o[:k], 1):
        print("  %d. %-16s %6.1f   %s" % (r, bc(LABEL[m]), s[m], " ".join("%s=%.1f" % (i, M[i][m]) for i in ids)))
    print("  August 331 BC: rank %d of %d, %.1f" % (1 + int((s < s[T]).sum()), NM, s[T]))
    return s


print("months compared:", NM, "from", bc(LABEL[0]), "to", bc(LABEL[-1]))
A5, A4, ALL = ["E1", "E2", "E3", "E4", "E5"], ["E7", "E8", "E9"], [e["entry_id"] for e in FIT]
# BM 35112 alone does not say on which side of beta Capricorni the Moon was and in which part of the night
e2 = dict(next(e for e in ENTRIES if e["entry_id"] == "E2"), part_of_night="either", dlon_cubits="", dlat_cubits="0.67", sign_known="no", free_window_cubits="1.5")
M["E2u"] = misfit(e2)
ranking("1. BM 35112 alone, month V", ["E1", "E2u", "E3", "E4", "E5"])
ranking("2. BM 35112 alone, months IV and V", ["E1", "E2u", "E3", "E4", "E5"] + A4)
total = ranking("3. BOTH TABLETS, nine entries", ALL, 10)
# BM 37037 alone: four entries, no distance from eta Piscium, day of alpha Tauri only 'before the 20th'
by = {e["entry_id"]: e for e in ENTRIES}
M["B2"] = M["E2"]
M["B3"] = misfit(dict(by["E3"], night_from="10", night_to="17", dlon_cubits="-1.5", sigma="1.2"))
M["B4"] = misfit(dict(by["E4"], night_from="15", night_to="19"))
M["B6"] = M["E6"]
ranking("4. BM 37037 alone, years 336-271 BC", ["B2", "B3", "B4", "B6"], 4, (YEAR >= -335) & (YEAR <= -270))

print("\n5. Best month of each rival year, nine entries")
rows = []
for y in list(range(-335, -270)) + [-181, -164, -127]:
    m = min(np.where(YEAR == y)[0], key=lambda q: total[q])
    rows.append([1 - y, LABEL[m], round(float(total[m]), 1)] + [round(float(M[i][m]), 1) for i in ALL])
    if 1 - y in (331, 330, 311, 310, 298, 297, 296, 182, 165, 128):
        print("  %d BC: %-14s %6.1f" % (1 - y, LABEL[m], total[m]))
with open(os.path.join(OUT, "best_month_per_year.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["year_bc", "month_begin_julian_astronomical_year", "total_misfit"] + ALL); w.writerows(rows)
with open(os.path.join(OUT, "all_months.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["month_begin_julian_astronomical_year", "total_misfit"] + ALL)
    for m in range(NM):
        w.writerow([LABEL[m], round(float(total[m]), 2)] + [round(float(M[i][m]), 2) for i in ALL])

print("\n6. Computed values, entry by entry (offset in longitude / latitude, cubits; E7 in degrees of time)")
rows = []
for y in (-330, -295, -296, -310):
    m = min(np.where(YEAR == y)[0], key=lambda q: total[q])
    print("  %s, total %.1f" % (bc(LABEL[m]), total[m]))
    for e in FIT:
        n, h, x, yy = misfit(e, detail=m)
        txt = "%.1f deg" % x if yy is None else "%+.1f / %+.1f" % (x, yy)
        print("     %s %-8s vs %-8s recorded %-5s night %2d%s  computed %s" % (e["entry_id"], e["moving_body"], e["reference"], e["recorded_value"], n, h, txt))
        rows.append([bc(LABEL[m]), e["entry_id"], n, {"e": "evening", "m": "morning", "": e["part_of_night"]}[h], round(x, 2), "" if yy is None else round(yy, 2), round(float(M[e["entry_id"]][m]), 2)])
with open(os.path.join(OUT, "computed_values.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["month", "entry_id", "best_night", "part_of_night", "dlon_cubits_or_time_degrees", "dlat_cubits", "squared_misfit"]); w.writerows(rows)

print("\n7. Leaving entries out: how often is August 331 BC still first?")
for k in (1, 2, 3):
    c = list(itertools.combinations(ALL, k))
    first = sum(int(np.argmin(sum(M[i] for i in ALL if i not in out)) == T) for out in c)
    print("  any %d of 9 removed: first in %d of %d cases" % (k, first, len(c)))

print("\n8. Month begin one day early or late, allowed for every month (the better of three)")
best = np.min([sum(misfit(e, pos=np.roll(POS, -s, axis=1), ival=np.roll(IVAL, -s, axis=1)) for e in FIT) for s in (-1, 0, 1)], axis=0)
o = np.argsort(best)[:4]
print("  ", "; ".join("%s %.1f" % (bc(LABEL[m]), best[m]) for m in o))

print("\n9. Held-out entries, obverse of BM 35112, read as month III of the same year")
h1 = np.min([misfit(by["H1"], body=b) for b in ("Mercury", "Venus", "Mars")], axis=0)
h2 = misfit(by["H2"])
for i, h in (("H1", h1), ("H2", h2)):
    print("  %s: August 331 BC scores %.2f; share of all months that do as well (score <= 1): %.3f" % (i, h[T], (h <= 1).mean()))
print("  H1 for Venus: night %d%s, %+.1f / %+.1f cubits; H2: computed %.1f deg" % (*misfit(by["H1"], body="Venus", detail=T), misfit(by["H2"], detail=T)[2]))
s = total + h1 + h2
print("   nine entries + both:", "; ".join("%s %.1f" % (bc(LABEL[m]), s[m]) for m in np.argsort(s)[:3]))

print("\n10. The conflict: Mars in month III of 331 BC")
for ref in ("tet Leo", "eps Leo"):
    for n in (4, 6, 9, 14):
        x, y = offset(-2, n, 0, "Mars", ref)
        print("   night %2d, Mars minus %s: %+.1f / %+.1f cubits" % (n, ref, x[T], y[T]))
for ref in ("tet Leo", "eps Leo"):
    s = total + h1 + h2 + misfit(dict(by["M1"], reference=ref))
    print("   all entries, Mars at %s: %s" % (ref, "; ".join("%s %.1f" % (bc(LABEL[m]), s[m]) for m in np.argsort(s)[:3])))

print("\n11. Background: stars, Jupiter and Venus turned by random angles, best of all months each time")
rng = np.random.default_rng(1)
b9, b8 = [], []
for _ in range(args.trials):
    turn = rng.uniform(20, 340)
    st = {k: np.column_stack([(v[:, 0] + turn) % 360, v[:, 1]]) for k, v in STARS.items()}
    p = POS.copy()
    p[..., 5, 0] = (POS[..., 5, 0] + rng.uniform(20, 340)) % 360
    p[..., 3, 0] = (POS[..., 3, 0] + rng.choice([-1, 1]) * rng.uniform(10, 40)) % 360
    v = {e["entry_id"]: misfit(e, pos=p, stars=st) for e in FIT if e["entry_id"] != "E2"}
    v["E2"], v["E2u"] = misfit(by["E2"], pos=p, stars=st), misfit(e2, pos=p, stars=st)
    b9.append(sum(v[i] for i in ALL).min())
    b8.append(sum(v[i] for i in ["E1", "E2u", "E3", "E4", "E5", "E7", "E8", "E9"]).min())
b9, b8 = np.array(b9), np.array(b8)
s8 = float(sum(M[i][T] for i in ["E1", "E2u", "E3", "E4", "E5", "E7", "E8", "E9"]))
print("   both tablets: %d trials, best %.1f, median %.1f; as good as %.1f: %.1f %%" % (len(b9), b9.min(), np.median(b9), total[T], 100 * (b9 <= total[T] + 1e-9).mean()))
print("   BM 35112 alone (E1-E5, E7-E9): best %.1f, median %.1f; as good as %.1f: %.1f %%" % (b8.min(), np.median(b8), s8, 100 * (b8 <= s8 + 1e-9).mean()))
np.savetxt(os.path.join(OUT, "background_best_scores.csv"), np.column_stack([b9, b8]), delimiter=",", fmt="%.2f", header="both_tablets,bm35112_alone", comments="")
