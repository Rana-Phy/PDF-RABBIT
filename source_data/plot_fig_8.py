import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.ticker import MaxNLocator
from matplotlib.gridspec import GridSpec

# =====================================================
# PATHS & DATA (self-contained inside source_data/)
# =====================================================
HERE     = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "Figure_8.csv")
OUT_PATH = os.path.join(HERE, "Figure_8.pdf")

TEMPS = [300, 325, 375, 425, 475]
PARTIALS = [   # (column prefix in Figure_8.csv, panel label)
    ("g_obs",   r"$g_{\mathrm{obs}}(r)$"),
    ("g_Ag-S",  r"Ag$-$S"),
    ("g_Ag-Ag", r"Ag$-$Ag"),
    ("g_S-S",   r"S$-$S"),
]

# =====================================================
# STYLE
# =====================================================
FIG_W, FIG_H = 4 * 0.8, 6 * 0.8
DPI          = 600
FS_LABEL     = 9.5
FS_TICK      = 8
FS_TAG       = 9
FS_LEGEND    = 9
HSPACE       = 0.0
PAD_INCHES   = 0.02
Y_MARGIN     = 0.05
XLIM         = (2.0, 6)
LW           = 1.5
TAG_XY       = (0.98, 0.95)
LEGEND_LOC   = "upper left"
LEGEND_PANEL = 3
STACK_OFFSET = 0.0
YLABEL_X     = -0.15
XLABEL_R     = r"$r\;(\mathrm{\AA})$"
YLABEL_G     = r"$g_{\alpha\beta}(r)\;(\mathrm{\AA^{-2}})$"

TEMP_COLORS = {
    300: "k",
    325: "c",
    375: "b",
    425: "limegreen",
    475: "r",
}
FALLBACK_COLORS = plt.get_cmap("tab10").colors

# =====================================================
# LOAD SOURCE DATA
# =====================================================
df = pd.read_csv(CSV_PATH)

temps = [T for T in TEMPS if f"{PARTIALS[0][0]}_{T}K" in df.columns]
colors = [
    TEMP_COLORS.get(T, FALLBACK_COLORS[i % len(FALLBACK_COLORS)])
    for i, T in enumerate(temps)
]

def get_r(df_src, temp):
    col = "r_A" if "r_A" in df_src.columns else f"r_A_{temp}K"
    return df_src[col].to_numpy()

# =====================================================
# FIGURE
# =====================================================
n = len(PARTIALS)
fig = plt.figure(figsize=(FIG_W, FIG_H))
gs  = GridSpec(n, 1, figure=fig, hspace=HSPACE)

axes = []
for p, (key, label) in enumerate(PARTIALS):
    ax = fig.add_subplot(gs[p, 0], sharex=axes[0] if p > 0 else None)
    ys_all = []
    for k, (T, c) in enumerate(zip(temps, colors)):
        r = get_r(df, T)
        y = df[f"{key}_{T}K"].to_numpy() + k * STACK_OFFSET
        valid = np.isfinite(r) & np.isfinite(y)
        r, y = r[valid], y[valid]

        m = np.ones_like(r, dtype=bool) if XLIM is None else (r >= XLIM[0]) & (r <= XLIM[1])
        ys_all.append(y[m])
        ax.plot(r, y, color=c, lw=LW, label=f"{T} K", zorder=2 + k)

    ax.axhline(0, color="gray", lw=0.5, ls="--", zorder=1)

    ys = np.concatenate(ys_all)
    dy = (ys.max() - ys.min()) or 1.0
    ax.set_ylim(ys.min() - Y_MARGIN * dy, ys.max() + Y_MARGIN * dy)
    if XLIM is not None:
        ax.set_xlim(*XLIM)

    ax.xaxis.set_minor_locator(ticker.AutoMinorLocator())
    ax.yaxis.set_minor_locator(ticker.AutoMinorLocator())
    ax.yaxis.set_major_locator(MaxNLocator(nbins=4, prune="both"))
    ax.tick_params(which="both", direction="out", top=False, right=False,
                   labelsize=FS_TICK)

    tag = rf"$\mathbf{{({chr(97 + p)})}}$ {label}"
    ax.text(*TAG_XY, tag, transform=ax.transAxes, ha="right", va="top",
            fontsize=FS_TAG)
    if p == LEGEND_PANEL:
        ax.legend(loc=LEGEND_LOC, ncol=1, fontsize=FS_LEGEND, framealpha=0.0,
                  handlelength=1.2, handletextpad=0.4, labelspacing=0.25,
                  borderpad=0.2)
    axes.append(ax)

for ax in axes[:-1]:
    ax.tick_params(labelbottom=False)
axes[-1].set_xlabel(XLABEL_R, fontsize=FS_LABEL)

fig.tight_layout()
fig.subplots_adjust(hspace=HSPACE)

axes[0].set_ylabel(YLABEL_G, fontsize=FS_LABEL)
axes[0].yaxis.set_label_coords(YLABEL_X, 1 - n / 2)

fig.savefig(OUT_PATH, dpi=DPI, bbox_inches="tight", pad_inches=PAD_INCHES)
plt.show()