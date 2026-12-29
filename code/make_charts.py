#!/usr/bin/env python3
"""Draws ../figures/fig3_sky_test.png from the tables written by run_all.py."""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

H = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(H, "..", "data", "results")
INK, MUTED, GRID, GREY, BLUE = "#0b0b0b", "#52514e", "#e1e0d9", "#b5b3aa", "#2a78d6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": "#c3c2b7", "svg.fonttype": "none"})
best = {}
for r in csv.DictReader(open(os.path.join(R, "all_months.csv"))):
    y = 1 - int(r["month_begin_julian_astronomical_year"].rsplit("-", 2)[0])
    v = float(r["total_misfit"])
    if y not in best or v < best[y]:
        best[y] = v
bg = [float(r["both_tablets"]) for r in csv.DictReader(open(os.path.join(R, "background_best_scores.csv")))]

fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 4.1), gridspec_kw={"width_ratios": [2.3, 1], "wspace": .22})
a.scatter([y for y in best if y != 331], [best[y] for y in best if y != 331], s=11, color=GREY, linewidths=0, zorder=2)
a.scatter([331], [best[331]], s=70, color=BLUE, edgecolors="white", linewidths=1.5, zorder=4)
a.annotate("August 331 BC: 3.5", (331, best[331]), xytext=(318, 1.5), fontsize=9.5, fontweight="bold", va="center")
for y, dx, dy in ((165, -6, 0), (128, -6, 0), (296, -6, 1), (297, -8, 2), (311, 14, -5)):
    a.scatter([y], [best[y]], s=26, color=MUTED, zorder=3, edgecolors="white", linewidths=.8)
    a.annotate("%d BC: %.1f" % (y, best[y]), (y, best[y]), xytext=(y + dx, best[y] + dy), fontsize=8.5, va="center", ha="left" if dx < 0 else "right", color=INK,
               bbox=dict(boxstyle="square,pad=.12", fc="white", ec="none", alpha=.85))
a.set_xlim(660, 22); a.set_ylim(118, -5)
a.set_xticks([600, 500, 400, 300, 200, 100]); a.set_xticklabels(["600 BC", "500", "400", "300", "200", "100 BC"])
a.set_ylabel("sum of squared misfits, nine entries (0 = perfect)")
a.set_title("Best month of every year, 652 to 31 BC", loc="left", fontsize=10.5, fontweight="bold")
b.hist(bg, bins=range(0, 52, 2), color=GREY, edgecolor="white", linewidth=1.2, zorder=2)
b.axvline(best[331], color=BLUE, lw=2, zorder=3)
b.annotate("331 BC: 3.5", (best[331], b.get_ylim()[1] * .97), xytext=(5, 0), textcoords="offset points", fontsize=9.5, fontweight="bold", va="top")
b.set_ylim(0, b.get_ylim()[1] * 1.16); b.set_xlabel("best score found in a random sky"); b.set_ylabel("number of random skies")
b.set_title("Chance: %d random skies" % len(bg), loc="left", fontsize=10.5, fontweight="bold")
for x in (a, b):
    x.grid(axis="y", color=GRID, lw=.8, zorder=0); x.set_axisbelow(True)
    for s in ("top", "right"):
        x.spines[s].set_visible(False)
    x.tick_params(length=0)
fig.savefig(os.path.join(H, "..", "figures", "fig3_sky_test.png"), dpi=200, bbox_inches="tight", facecolor="white")
print("figures/fig3_sky_test.png")
