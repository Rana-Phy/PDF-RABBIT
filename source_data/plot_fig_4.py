#!/usr/bin/env python
# coding: utf-8
"""
Standalone plotting script for Figure 4 from Figure_4.csv.
"""
import os
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# =====================================================
# PATHS & DATA (self-contained inside source_data/)
# =====================================================
HERE      = os.path.dirname(os.path.abspath(__file__))
CSV_PATH  = os.path.join(HERE, "Figure_4.csv")
OUT_PDF   = os.path.join(HERE, "Figure_4.pdf")

MATERIALS = ["Ni", "Ti", "W", "CeO2", "ZnO", "TiO2"]   # row-major into 2 x 3

# =====================================================
# STYLE SETTINGS
# =====================================================
FIG_W, FIG_H = 4.5*2, 4.8
DPI_SAVE     = 600
FS_LABEL     = 8
FS_TICK      = 8
FS_LEGEND    = 8
FS_TAG       = 8.5
LABEL_XY     = (0.5, 0.975)
WSPACE       = 0.2
HSPACE       = 0.1
R_XMIN       = 1.0
R_XMAX       = 50
Y_MARGIN     = 0.12

OBS_STYLE   = dict(marker='o', ms=1.5, mfc='w', mec='b', mew=0.333,
                   ls='none', alpha=0.75, label='Measured')
CALC_STYLE  = dict(color='r', lw=0.75, label='Fitted')
DIFF_STYLE  = dict(color='g', lw=0.8)
COLOR_ZERO  = "k"
LW_ZERO     = 0.75

SHOW_DIFF     = True
DIFF_BASE_PAD = 1.0
DIFF_YMIN_PAD = 1.0
DIFF_LABEL    = True

SHOW_RWP  = True
RWP_XY    = (0.15, 0.975)

LEGEND_LOC = "upper right"
LEGEND_KW  = dict(fontsize=FS_LEGEND, framealpha=0.25, edgecolor="#aaaaaa",
                  handlelength=1.1, handletextpad=0.4, labelspacing=0.3,
                  borderpad=0.3, borderaxespad=0.3)

XLABEL_R      = r"$r\;(\mathrm{\AA})$"
YLABEL_GR     = r"$G(r)\;(\mathrm{\AA^{-2}})$"
YLABEL_COORDS = (-0.14, 0.5)
# =====================================================

tags = "abcdefghijklmnop"
ncol = 3
nrow = int(np.ceil(len(MATERIALS) / ncol))


def formula(sample):                     # CeO2 -> CeO$_2$
    return re.sub(r"(\d+)", r"$_{\1}$", sample)


df = pd.read_csv(CSV_PATH)

fig, axes = plt.subplots(nrow, ncol, figsize=(FIG_W, FIG_H), sharex=True)
axes = np.atleast_2d(axes)

for idx, sample in enumerate(MATERIALS):
    row, col = divmod(idx, ncol)
    ax = axes[row, col]
    prefix = f"Panel_{tags[idx]}_{sample}"
    obs_col = f"{prefix}_G_obs_Ainv2"

    if obs_col not in df.columns:
        ax.text(0.5, 0.5, f"{sample}\n(missing data)", ha="center", va="center",
                transform=ax.transAxes, fontsize=FS_TAG)
        continue

    r_col  = "r_A" if "r_A" in df.columns else f"r_A_{sample}"
    r      = df[r_col].to_numpy(dtype=float)
    g_obs  = df[obs_col].to_numpy(dtype=float)
    g_calc = df[f"{prefix}_G_calc_Ainv2"].to_numpy(dtype=float)
    diff   = df[f"{prefix}_G_diff_Ainv2"].to_numpy(dtype=float)

    valid = np.isfinite(r) & np.isfinite(g_obs) & np.isfinite(g_calc) & np.isfinite(diff)
    m = valid & (r >= R_XMIN) & (r <= R_XMAX)
    r, g_obs, g_calc, diff = r[m], g_obs[m], g_calc[m], diff[m]

    ax.plot(r, g_obs,  **OBS_STYLE)
    ax.plot(r, g_calc, **CALC_STYLE)

    ymin = min(g_obs.min(), g_calc.min())
    ymax = max(g_obs.max(), g_calc.max())
    y_bottom = None

    if SHOW_DIFF:
        baseline = ymin - DIFF_BASE_PAD
        ax.axhline(baseline, color=COLOR_ZERO, lw=LW_ZERO*0.8, zorder=1)
        ax.plot(r, diff + baseline, **DIFF_STYLE, zorder=2)
        y_bottom = (diff + baseline).min() - DIFF_YMIN_PAD
        if DIFF_LABEL and idx == 0:
            ax.text(R_XMAX-13, baseline + 0.75, " Difference",
                    fontsize=FS_LEGEND, va="bottom", ha="left", zorder=5)

    pad = Y_MARGIN * (ymax - ymin)
    ylo = y_bottom if y_bottom is not None else ymin - pad
    ax.set_ylim(ylo, ymax + pad)
    ax.set_xlim(R_XMIN, R_XMAX)
    ax.axhline(0, color=COLOR_ZERO, lw=LW_ZERO, zorder=0)

    if idx == 2:
        ax.legend(loc=LEGEND_LOC, **LEGEND_KW)
    ax.xaxis.set_minor_locator(ticker.AutoMinorLocator())
    ax.yaxis.set_minor_locator(ticker.AutoMinorLocator())
    ax.tick_params(which="both", direction="out", top=False, right=False,
                   labelsize=FS_TICK)

    tag = rf"$\mathbf{{({tags[idx]})}}$"
    ax.text(*LABEL_XY, f"{tag} {formula(sample)}", transform=ax.transAxes,
            fontsize=FS_TAG, va="top", ha="center")

    if SHOW_RWP:
        rwp = 100.0 * np.sqrt(np.sum(diff**2) / np.sum(g_obs**2))
        ax.text(*RWP_XY, rf"$R_{{w}}={rwp:.1f}\%$", transform=ax.transAxes,
                fontsize=FS_LEGEND, va="top", ha="center")

    if row == nrow - 1:
        ax.set_xlabel(XLABEL_R, fontsize=FS_LABEL)
    if col == 0:
        ax.set_ylabel(YLABEL_GR, fontsize=FS_LABEL)
        if YLABEL_COORDS is not None:
            ax.yaxis.set_label_coords(*YLABEL_COORDS)

for j in range(len(MATERIALS), nrow*ncol):
    r_, c_ = divmod(j, ncol)
    axes[r_, c_].axis("off")

fig.tight_layout()
fig.subplots_adjust(wspace=WSPACE, hspace=HSPACE)
fig.savefig(OUT_PDF, dpi=DPI_SAVE, bbox_inches="tight")
print("saved Figure_4.pdf")
plt.show()