import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.lines import Line2D
from matplotlib.gridspec import GridSpec, GridSpecFromSubplotSpec

# =====================================================
# PATHS & CONFIGURATION
# =====================================================
HERE     = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, 'Figure_2.csv')
OUT_PDF  = os.path.join(HERE, 'Figure_2.pdf')

PDF_CONFIGS = [
    ("Panel_b_Q0",   r"$Q=0$ approx."),
    ("Panel_c_Qdep", r"$Q$-dependent"),
]

# --- Figure & Layout ---
FIG_W, FIG_H = 3.57, 6
DPI          = 600
HSPACE       = 0.00
HSPACE_OUTER = 0.2
HEIGHT_RATIO = [1.0, 2.0]

# --- Fonts ---
FS_LABEL = 7.5
FS_TICK  = 7.5
FS_TAG   = 7.0

# --- Refined-PDF settings ---
TAG_XY_PDF   = (0.5, 0.95)
TAG_XY_W     = (0.5, 0.95)
TAG_HA       = "center"
LEGEND_LOC   = "upper right"
DIFF_GAP     = 0.05
Y_PAD_TOP    = 0.05
Y_PAD_BOT    = 0.05
FRAME_ON     = True
FRAME_ALPHA  = 0.5
YLABEL_SHIFT = 0.085

# --- Colors ---
COLOR_MEASURED = 'b'
COLOR_FITTED   = 'r'
COLOR_DIFF     = 'g'
COLOR_WEIGHTS  = ['navy', 'c', 'k']

# --- Y ticks ---
YTICK_NBINS_PDF = 5
YTICK_NBINS_W   = 4

# --- Axis labels ---
XLABEL_Q  = r"$Q\;(\mathrm{\AA^{-1}})$"
YLABEL_W  = r"$w_{\alpha\beta}$"
XLABEL_R  = r"$r\;(\mathrm{\AA})$"
YLABEL_G2 = r"$G(r)\;(\mathrm{\AA^{-2}})$"

tags = [f"({chr(97 + i)})" for i in range(1 + len(PDF_CONFIGS))]

# =====================================================
# DATA FUNCTIONS
# =====================================================
def clean_col(df, col):
    arr = df[col].to_numpy(dtype=float)
    return arr[np.isfinite(arr)]

def load_refined_pdf(df, prefix):
    r_col = f"{prefix}_r_A"
    if r_col not in df.columns:
        return None
    r = clean_col(df, r_col)
    o = clean_col(df, f"{prefix}_G_obs_Ainv2")
    c = clean_col(df, f"{prefix}_G_calc_Ainv2")
    return r, o, c

def set_data_yticks(ax, lo, hi, nbins):
    ticks = ticker.MaxNLocator(nbins=nbins, steps=[1, 2, 5, 10],
                               integer=True).tick_values(lo, hi)
    tol = 1e-9 * max(abs(hi - lo), 1.0)
    ticks = np.unique(np.round(ticks))
    ticks = [t for t in ticks if lo - tol <= t <= hi + tol]
    ax.set_yticks(ticks)
    ax.yaxis.set_major_formatter(ticker.FuncFormatter(lambda v, _: f"{int(round(v))}"))
    ax.tick_params(axis='y', which='both', labelsize=FS_TICK)

def add_legend(ax):
    handles = [
        Line2D([], [], ls='none', marker='o', ms=1.5, mfc='none',
               mec=COLOR_MEASURED, mew=0.25, alpha=0.5, label='Measured'),
        Line2D([], [], color=COLOR_FITTED, lw=0.75, label='Fitted'),
        Line2D([], [], color=COLOR_DIFF, lw=0.55, label='Difference'),
    ]
    ax.legend(handles=handles, loc=LEGEND_LOC, ncol=1,
              fontsize=FS_TICK-1, frameon=FRAME_ON, framealpha=FRAME_ALPHA,
              edgecolor="#aaaaaa", handletextpad=0.4, labelspacing=0.3,
              borderpad=0.1, handlelength=1.2)

def rw(o, c):
    m = np.isfinite(o) & np.isfinite(c)
    o, c = o[m], c[m]
    denom = np.sum(o ** 2)
    return 100.0 * np.sqrt(np.sum((o - c) ** 2) / denom) if denom > 0 else np.nan

def draw_weights(ax, df, tag):
    q = clean_col(df, "Panel_a_Q_Ainv")
    qmax = float(clean_col(df, "Panel_a_qmax_Ainv")[0]) if "Panel_a_qmax_Ainv" in df.columns else q.max()
    inside = q <= qmax
    w_cols = [c for c in df.columns if c.startswith("Panel_a_w_")]

    for k, col in enumerate(w_cols):
        pair_label = col.replace("Panel_a_w_", "").replace("-", "$-$")
        w = clean_col(df, col)
        color = COLOR_WEIGHTS[k % len(COLOR_WEIGHTS)]
        ax.plot(q[inside], w[inside], lw=0.75, color=color, label=pair_label)
        ax.axhline(w[0], color=color, lw=0.5, ls=':', alpha=0.9)

    ax.set_xlim(0, qmax)
    ax.set_ylim(0, 1)
    ax.set_xlabel(XLABEL_Q, fontsize=FS_LABEL)
    ax.set_ylabel(YLABEL_W, fontsize=FS_LABEL, labelpad=2)
    ax.yaxis.set_major_locator(ticker.MaxNLocator(nbins=YTICK_NBINS_W))
    ax.text(*TAG_XY_W, rf"$\mathbf{{{tag}}}$ scattering weights",
            transform=ax.transAxes, ha=TAG_HA, va="top", fontsize=FS_TAG)
    ax.legend(loc="center right", ncol=1, fontsize=FS_TICK-1,
              frameon=FRAME_ON, framealpha=FRAME_ALPHA, edgecolor="#aaaaaa",
              handletextpad=0.4, labelspacing=0.3, borderpad=0.1, handlelength=1.2)

def draw_refined_pdf(ax, d, tag, label):
    r, o, c = d

    g_lo = np.nanmin(o)
    g_hi = np.nanmax([np.nanmax(o), np.nanmax(c)])
    g_range = (g_hi - g_lo) or 1.0

    offset = g_lo - DIFF_GAP * g_range
    diff   = o - c + offset

    ax.plot(r, o, 'o', mec=COLOR_MEASURED, mfc='w', ms=1.5, mew=0.25,
            alpha=0.5, zorder=2)
    ax.plot(r, c, color=COLOR_FITTED, lw=0.75, zorder=3)
    ax.plot(r, diff, color=COLOR_DIFF, lw=0.75, zorder=2)
    ax.axhline(offset, color='gray', lw=0.5, ls=':', zorder=1)

    ax.set_xlim(r.min(), r.max())
    ax.set_ylim(np.nanmin(diff) - Y_PAD_BOT * g_range,
                g_hi + Y_PAD_TOP * g_range)
    set_data_yticks(ax, g_lo, g_hi, YTICK_NBINS_PDF)

    ax.text(*TAG_XY_PDF, rf"$\mathbf{{{tag}}}$ {label} ($R_w$={rw(o, c):.1f}%)",
            transform=ax.transAxes, ha=TAG_HA, va="top", fontsize=FS_TAG)

# =====================================================
# MAIN PLOTTING CODE
# =====================================================
def plot_q_dependence():
    df = pd.read_csv(CSV_PATH)

    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI)
    outer = GridSpec(2, 1, figure=fig, height_ratios=HEIGHT_RATIO,
                     hspace=HSPACE_OUTER)

    ax_w    = fig.add_subplot(outer[0])
    gs_pdf  = GridSpecFromSubplotSpec(len(PDF_CONFIGS), 1,
                                      subplot_spec=outer[1], hspace=HSPACE)
    axes_pdf = [fig.add_subplot(gs_pdf[i]) for i in range(len(PDF_CONFIGS))]

    draw_weights(ax_w, df, tags[0])

    for i, (prefix, label) in enumerate(PDF_CONFIGS):
        ax = axes_pdf[i]
        d  = load_refined_pdf(df, prefix)
        if d is not None:
            draw_refined_pdf(ax, d, tags[1 + i], label)
            if i == 0:
                add_legend(ax)
        if i < len(PDF_CONFIGS) - 1:
            ax.tick_params(labelbottom=False)

    axes_pdf[-1].set_xlabel(XLABEL_R, fontsize=FS_LABEL)

    fig.tight_layout()

    top    = axes_pdf[0].get_position()
    bottom = axes_pdf[-1].get_position()
    fig.text(top.x0 - YLABEL_SHIFT, 0.5*(top.y1 + bottom.y0), YLABEL_G2,
             rotation="vertical", va="center", ha="center", fontsize=FS_LABEL)

    for ax in [ax_w] + axes_pdf:
        ax.tick_params(axis='both', which='both', labelsize=FS_TICK)
        for lab in ax.get_xticklabels() + ax.get_yticklabels():
            lab.set_fontsize(FS_TICK)

    plt.savefig(OUT_PDF, dpi=DPI, bbox_inches='tight', pad_inches=0.02)
    plt.show()

if __name__ == '__main__':
    plot_q_dependence()