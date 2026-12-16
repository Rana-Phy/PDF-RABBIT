import os, re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

HERE      = os.path.dirname(os.path.abspath(__file__))
CSV_PATH  = os.path.join(HERE, "Figure_3.csv")
OUT_PDF   = os.path.join(HERE, "Figure_3.pdf")

BEAMLINES = [{"title": "BL04B2"}, {"title": "BL13XU"}]
MATERIALS = ["CeO2", "ZnO", "Ti"]

FIG_W, FIG_H  = 4.5*2, 4.5
DPI           = 600
FS_LABEL      = 8
FS_TICK       = 8
FS_LEGEND     = 8
FS_TAG        = 7.5
LABEL_XY      = (0.02, 0.975)
WSPACE        = 0.2
HSPACE        = 0.1
R_XMAX        = 50
R_XMIN        = 0.5
Y_MARGIN      = 0.15
LW            = 0.75

COLORS        = ["b", "r", "k", "g"]
CMAP          = "viridis"
LW_ZERO       = 0.75
COLOR_ZERO    = "k"
LEGEND_LOC    = "upper right"
LEGEND_KW     = dict(fontsize=FS_LEGEND, framealpha=0.25, edgecolor="#aaaaaa",
                     handlelength=1.1, handletextpad=0.4, labelspacing=0.3,
                     borderpad=0.3, borderaxespad=0.3)

SHOW_DIFF     = True
DIFF_LW       = 1.0
DIFF_BASE_PAD = 1.0
DIFF_ZERO_LS  = "-"
DIFF_YMIN_PAD = 1.0
DIFF_LABEL    = True

XLABEL_R      = r"$r\;(\mathrm{\AA})$"
YLABEL_GR     = r"$G(r)\;(\mathrm{\AA^{-2}})$"
YLABEL_COORDS = (-0.14, 0.5)
DPI_SAVE      = 600

df = pd.read_csv(CSV_PATH)
tags = "abcdefghijklmnop"
nrow, ncol = len(BEAMLINES), len(MATERIALS)
fig, axes = plt.subplots(nrow, ncol, figsize=(FIG_W, FIG_H), sharex=True)
axes = np.atleast_2d(axes)

for row, bl in enumerate(BEAMLINES):
    for col, sample in enumerate(MATERIALS):
        ax = axes[row, col]
        panel_id = tags[row * ncol + col]
        prefix = f"Panel_{panel_id}_{sample}_{bl['title']}_"

        pat = re.compile(rf"^{re.escape(prefix)}(\d+)s_G_Ainv2$")
        time_cols = {}
        for col_name in df.columns:
            m = pat.match(col_name)
            if m:
                time_cols[int(m.group(1))] = col_name

        times = sorted(time_cols)
        if not times:
            ax.set_title(f"{sample}: no data", fontsize=FS_TAG)
            continue

        if COLORS:
            colors = [COLORS[k % len(COLORS)] for k in range(len(times))]
        else:
            cmap = plt.get_cmap(CMAP)
            colors = [cmap(k / max(1, len(times) - 1)) for k in range(len(times))]
        color_of = dict(zip(times, colors))

        data = {}
        ymins, ymaxs = [], []
        y_bottom = None
        for t in reversed(times):
            r = df[f"{prefix}{t}s_r_A"].to_numpy()
            g = df[f"{prefix}{t}s_G_Ainv2"].to_numpy()
            valid = np.isfinite(r) & np.isfinite(g)
            r, g = r[valid], g[valid]
            mask = r <= R_XMAX
            r, g = r[mask], g[mask]
            data[t] = (r, g)
            ax.plot(r, g, color=color_of[t], lw=LW, label=f"{t} s")
            ymins.append(np.min(g)); ymaxs.append(np.max(g))

        if SHOW_DIFF and len(times) >= 2:
            t_long = times[-1]
            r_l, g_l = data[t_long]
            baseline = min(ymins) - DIFF_BASE_PAD
            ax.axhline(baseline, color=COLOR_ZERO, lw=LW_ZERO * 0.8,
                       ls=DIFF_ZERO_LS, zorder=1)
            diff_mins = []
            for z, t in enumerate(times):
                if t == t_long:
                    continue
                r_t, g_t = data[t]
                g_l_i = np.interp(r_t, r_l, g_l)
                diff = g_t - g_l_i
                ax.plot(r_t, diff + baseline, color=color_of[t], lw=DIFF_LW,
                        zorder=2 + z)
                diff_mins.append(np.min(diff + baseline))
                ymaxs.append(np.max(diff + baseline))
            if diff_mins:
                y_bottom = min(diff_mins) - DIFF_YMIN_PAD
            if DIFF_LABEL and row == 0 and col == 0:
                ax.text(R_XMAX-13, baseline + 0.75, r" Difference",
                        fontsize=FS_LEGEND, va="bottom", ha="left", zorder=5)

        ymin, ymax = min(ymins), max(ymaxs)
        pad = Y_MARGIN * (ymax - ymin)
        ylo = y_bottom if y_bottom is not None else ymin - pad
        ax.set_ylim(ylo, ymax + pad)
        ax.set_xlim(R_XMIN, R_XMAX)
        ax.axhline(0, color=COLOR_ZERO, lw=LW_ZERO, zorder=7)
        ax.legend(loc=LEGEND_LOC, **LEGEND_KW)
        ax.xaxis.set_minor_locator(ticker.AutoMinorLocator())
        ax.yaxis.set_minor_locator(ticker.AutoMinorLocator())
        ax.tick_params(which="both", direction="out", top=False, right=False,
                       labelsize=FS_TICK)
        tag = rf"$\mathbf{{({tags[row*ncol + col]})}}$"
        formula = re.sub(r"(\d+)", r"$_{\1}$", sample)
        ax.text(*LABEL_XY, f"{tag} {formula} - {bl['title']}",
                transform=ax.transAxes, fontsize=FS_TAG, va="top", ha="left")
        if row == nrow - 1:
            ax.set_xlabel(XLABEL_R, fontsize=FS_LABEL)
        if col == 0:
            ax.set_ylabel(YLABEL_GR, fontsize=FS_LABEL)
            if YLABEL_COORDS is not None:
                ax.yaxis.set_label_coords(*YLABEL_COORDS)

fig.tight_layout()
fig.subplots_adjust(wspace=WSPACE, hspace=HSPACE)
fig.savefig(OUT_PDF, dpi=DPI_SAVE, bbox_inches="tight")
plt.show()