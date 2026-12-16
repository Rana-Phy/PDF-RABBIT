import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.gridspec import GridSpec

# ===================== PATHS & DATA (self-contained inside source_data/) =====================
HERE     = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "Figure_6.csv")
OUT_PATH = os.path.join(HERE, "Figure_6.pdf")

# ===================== STYLE & CONTROLS =====================
FIG_W, FIG_H  = 3.5, 4.5  # Single-column width (3.5 in)
DPI           = 600
FS_LABEL      = 9
FS_TICK       = 9
FS_TAG        = 9
FS_LEGEND     = 8.5
TAG_XY        = (0.04, 0.96)
Y_MARGIN      = 0.03
YLABEL_OFFSET = 0.095     # Keeps g_\alpha\beta(r) safely inside the left edge

R_MIN, R_MAX  = 1.5, 5.0
XTICKS        = [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0]
YTICKS        = [0.0, 1.0, 2.0, 3.0]

XLABEL_R = r"$r\;(\mathrm{\AA})$"
YLABEL_G = r"$g_{\alpha\beta}(r)\;(\mathrm{\AA^{-2}})$"

ROWS = [("YAG_230", r"(a) Cubic $(Ia\bar{3}d)$"),
        ("YAG_148", r"(b) Trigonal $(R\bar{3})$")]

PARTIALS = [
    ("g_calc",  "Fitted",                  "r",          "-", 1.25),
    ("g_Al-O",  r"$\mathrm{Al\text{-}O}$", "k",          "-", 1.25),
    ("g_Y-O",   r"$\mathrm{Y\text{-}O}$",  "g",          "-", 1.25),
    ("g_O-O",   r"$\mathrm{O\text{-}O}$",  "lime",       "-", 1.25),
    ("g_Y-Al",  r"$\mathrm{Y\text{-}Al}$", "orange",     "-", 1.25),
    ("g_Al-Al", r"$\mathrm{Al\text{-}Al}$","magenta",    "-", 1.50),
    ("g_Y-Y",   r"$\mathrm{Y\text{-}Y}$",  "c",          "-", 1.50),
]

# ===================== LOAD SOURCE DATA =====================
df = pd.read_csv(CSV_PATH)

def get_r(df_src, key):
    col = "r_A" if "r_A" in df_src.columns else f"r_A_{key}"
    return df_src[col].to_numpy()

# ===================== HELPERS =====================
def style(ax):
    ax.tick_params(which="both", direction="out", top=False, right=False, labelsize=FS_TICK)

# ===================== FIGURE =====================
fig = plt.figure(figsize=(FIG_W, FIG_H))
gs  = GridSpec(2, 1, figure=fig, hspace=0.0)

axs = []
global_yall = []

for row_idx, (key, tag) in enumerate(ROWS):
    r_full = get_r(df, key)
    g_obs_full = df[f"g_obs_{key}"].to_numpy()

    valid = np.isfinite(r_full) & np.isfinite(g_obs_full)
    mask = valid & (r_full >= R_MIN) & (r_full <= R_MAX)
    r = r_full[mask]
    g_obs = g_obs_full[mask]

    ax = fig.add_subplot(gs[row_idx, 0], sharex=axs[0] if axs else None)
    axs.append(ax)

    # Plot g_obs as open blue circles
    ax.plot(r, g_obs, 'o', mec='b', mfc='w', ms=1.5, mew=0.33,
            label=r"$g_{\mathrm{obs}}(r)$", zorder=1)

    global_yall.append(g_obs)
    for idx, (col_key, label, color, ls, lw) in enumerate(PARTIALS):
        y = df[f"{col_key}_{key}"].to_numpy()[mask]
        z = 2 if col_key == "g_calc" else (3 + idx)
        ax.plot(r, y, color=color, ls=ls, lw=lw, label=label, zorder=z)
        global_yall.append(y)

    ax.axhline(0, color="gray", lw=0.4, ls="-", zorder=0)
    ax.set_xlim(R_MIN, R_MAX)
    ax.set_xticks(XTICKS)
    ax.set_yticks(YTICKS)
    ax.yaxis.set_major_formatter(ticker.FormatStrFormatter("%.1f"))
    ax.yaxis.set_minor_locator(ticker.AutoMinorLocator())
    style(ax)

    ax.text(*TAG_XY, tag, transform=ax.transAxes, ha="left", va="top",
            fontsize=FS_TAG, fontweight="bold")

    if row_idx == 1:
        leg = ax.legend(loc="upper right", ncol=1, frameon=False, fontsize=FS_LEGEND+1,
                        handlelength=1.4, labelspacing=0.22, markerscale=2.5)
        leg.legend_handles[0].set_markeredgewidth(0.6)

    if row_idx < len(ROWS) - 1:
        ax.tick_params(labelbottom=False)
    else:
        ax.set_xlabel(XLABEL_R, fontsize=FS_LABEL)

all_vals = np.concatenate(global_yall)
all_vals = all_vals[np.isfinite(all_vals)]
ymin, ymax = all_vals.min(), all_vals.max()
dy = ymax - ymin
for ax in axs:
    ax.set_ylim(ymin - Y_MARGIN * dy, ymax + Y_MARGIN * dy)

fig.subplots_adjust(hspace=0.0, left=0.16, right=0.98, top=0.98, bottom=0.11)

pos_bottom = axs[-1].get_position()
pos_top    = axs[0].get_position()
y_center   = (pos_bottom.y0 + pos_top.y1) / 2.0
fig.text(pos_bottom.x0 - YLABEL_OFFSET, y_center, YLABEL_G,
         fontsize=FS_LABEL, va="center", ha="right", rotation="vertical")

fig.savefig(OUT_PATH, dpi=DPI, bbox_inches="tight")
plt.show()