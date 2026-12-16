import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from matplotlib.lines import Line2D
from matplotlib.gridspec import GridSpec, GridSpecFromSubplotSpec

# =====================================================
# PATHS & CONFIGURATION (self-contained inside source_data/)
# =====================================================
HERE     = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, 'Figure_7.csv')
OUT_PATH = os.path.join(HERE, 'Figure_7.pdf')

# Left Column (XRD): 5 panels (475K Cubic down to 300K)
RR_CONFIGS = [
    (475, "Cubic"),
    (425, "Monoclinic"),
    (375, "Monoclinic"),
    (325, "Monoclinic"),
    (300, "Monoclinic"),
]

# Right Column (PDF): 5 panels (475K Monoclinic & Cubic down to 300K)
PDF_CONFIGS = [
    (475, "Monoclinic"),
    (475, "Cubic"),
    (425, "Monoclinic"),
    (375, "Monoclinic"),
    (300, "Monoclinic"),
]

# --- Figure & Layout Options ---
FIG_W, FIG_H    = 7.0, 4.5
DPI             = 600
WSPACE          = 0.18
HSPACE          = 0.00

# --- Fonts ---
FS_LABEL        = 6.0
FS_TICK         = 6.0
FS_TAG          = 6.0
FS_RW           = 6.0

# --- Refined-PDF settings ---
R_SPLIT          = 10.0
TAG_XY_PDF       = (0.98, 0.95)
TAG_XY_RR        = (0.98, 0.95)
LEGEND_LOC       = "upper center"
LEGEND_ON_PDF    = False
RW_S_XY          = (0.48, 0.77)
RW_L_XY          = (0.52, 0.77)
DIFF_GAP         = 0.15
Y_MARGIN_PDF     = 0.05
LW_SPLIT, COLOR_SPLIT, LS_SPLIT = 1, "grey", "-"
SHADE_LO_COLOR   = "lightgrey"
SHADE_HI_COLOR   = "lavender"
SHADE_ALPHA      = 0.05
XTICKS_LO_STEP_R = 2
XTICKS_HI_STEP_R = 10

# --- Color Scheme ---
COLOR_MEASURED   = 'b'
COLOR_FITTED     = 'r'
COLOR_DIFF       = 'g'
COLOR_CUBIC      = 'dimgrey'
COLOR_MONOCLINIC = 'dimgrey'

# --- Y ticks ---
YTICK_NBINS_RR  = 5
YTICK_NBINS_PDF = 5

# Axis Labels
XLABEL_Q  = r"$Q\;(\mathrm{\AA^{-1}})$"
YLABEL_RR = r"Intensity ($\times 10^{3}$ CPS)"
XLABEL_R  = r"$r\;(\mathrm{\AA})$"
YLABEL_G2 = r"$G(r)\;(\mathrm{\AA^{-2}})$"

tags_rr  = [f"({chr(97 + i)})" for i in range(len(RR_CONFIGS))][::-1]
tags_pdf = [f"({chr(97 + len(RR_CONFIGS) + i)})" for i in range(len(PDF_CONFIGS))][::-1]

# =====================================================
# HELPERS & LOADERS
# =====================================================
def clean_col(df, col):
    s = df[col].to_numpy(dtype=float)
    return s[np.isfinite(s)]

def make_split_transform(lo, split, hi):
    def forward(x):
        x = np.asarray(x, dtype=float)
        out = np.empty_like(x)
        lo_mask = x <= split
        out[lo_mask]  = (x[lo_mask] - lo) / (split - lo) * 0.5
        out[~lo_mask] = 0.5 + (x[~lo_mask] - split) / (hi - split) * 0.5
        return out

    def inverse(y):
        y = np.asarray(y, dtype=float)
        out = np.empty_like(y)
        lo_mask = y <= 0.5
        out[lo_mask]  = lo + y[lo_mask] / 0.5 * (split - lo)
        out[~lo_mask] = split + (y[~lo_mask] - 0.5) * 2.0 * (hi - split)
        return out

    return forward, inverse

def load_rr_from_csv(df, tag, temp, struct_label):
    panel_id = tag.strip("()")
    prefix = f"Panel_{panel_id}_XRD_{temp}K_{struct_label}"
    q_col = f"{prefix}_Q_Ainv"
    if q_col not in df.columns:
        return None

    q_vals = clean_col(df, q_col)
    y_obs  = clean_col(df, f"{prefix}_I_obs_1e3CPS")
    y_cal  = clean_col(df, f"{prefix}_I_calc_1e3CPS")
    y_diff = clean_col(df, f"{prefix}_I_diff_1e3CPS")

    phase_color = COLOR_CUBIC if struct_label == "Cubic" else COLOR_MONOCLINIC
    bragg_dict = {}
    bragg_col = f"{prefix}_Bragg_Q_Ainv"
    if bragg_col in df.columns:
        bragg_pos = clean_col(df, bragg_col)
        if len(bragg_pos) > 0:
            bragg_dict[struct_label] = (bragg_pos, phase_color)

    return q_vals, y_obs, y_cal, y_diff, bragg_dict

def load_pdf_from_csv(df, tag, temp, struct_label):
    panel_id = tag.strip("()")
    prefix = f"Panel_{panel_id}_PDF_{temp}K_{struct_label}"
    r10_col = f"{prefix}_short_r_A"
    if r10_col not in df.columns:
        return None

    r10 = clean_col(df, r10_col)
    o10 = clean_col(df, f"{prefix}_short_G_obs_Ainv2")
    c10 = clean_col(df, f"{prefix}_short_G_calc_Ainv2")

    r50 = clean_col(df, f"{prefix}_long_r_A")
    o50 = clean_col(df, f"{prefix}_long_G_obs_Ainv2")
    c50 = clean_col(df, f"{prefix}_long_G_calc_Ainv2")

    return r10, o10, c10, r50, o50, c50

def set_data_yticks(ax, lo, hi, nbins):
    ticks = ticker.MaxNLocator(nbins=nbins, steps=[1, 2, 5, 10], integer=True).tick_values(lo, hi)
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
              fontsize=FS_TICK, framealpha=0.0, edgecolor="#aaaaaa",
              handletextpad=0.4, labelspacing=0.3, borderpad=0.1, handlelength=1.2)

def rw(o, c):
    m = np.isfinite(o) & np.isfinite(c)
    o, c = o[m], c[m]
    denom = np.sum(o ** 2)
    return 100.0 * np.sqrt(np.sum((o - c) ** 2) / denom) if denom > 0 else np.nan

def draw_refined_pdf(ax, d, tag, temp, struct_label, r_lo, r_hi, fwd, inv, xticks):
    r10, o10, c10, r50, o50, c50 = d
    ax.axvspan(r_lo, R_SPLIT, color=SHADE_LO_COLOR, alpha=SHADE_ALPHA, lw=0, zorder=0)
    ax.axvspan(R_SPLIT, r_hi, color=SHADE_HI_COLOR, alpha=SHADE_ALPHA, lw=0, zorder=0)

    offset = np.nanmin([np.nanmin(o10), np.nanmin(o50)]) - DIFF_GAP
    yall = [np.array([offset])]
    for r, o, c in [(r10, o10, c10), (r50, o50, c50)]:
        ax.plot(r, o, 'o', mec=COLOR_MEASURED, mfc='w', ms=1.5, mew=0.25, alpha=0.5, zorder=2)
        ax.plot(r, c, color=COLOR_FITTED, lw=0.75, zorder=3)
        ax.plot(r, o - c + offset, color=COLOR_DIFF, lw=0.75, zorder=2)
        yall += [o, c, o - c + offset]
    ax.axhline(offset, color='gray', lw=0.5, ls=':', zorder=1)

    rw_lo = rw(o10, c10)
    hi    = r50 > R_SPLIT
    rw_hi = rw(o50[hi], c50[hi])

    ax.axvline(R_SPLIT, color=COLOR_SPLIT, lw=LW_SPLIT, ls=LS_SPLIT, zorder=4, alpha=0.75)
    ax.set_xscale("function", functions=(fwd, inv))
    ax.set_xticks(xticks)
    ax.set_xlim(r_lo, r_hi)

    ys = np.concatenate(yall)
    ys = ys[np.isfinite(ys)]
    dy = (ys.max() - ys.min()) or 1.0
    ax.set_ylim(ys.min() - Y_MARGIN_PDF * dy, ys.max() + Y_MARGIN_PDF * dy)
    data_lo = np.nanmin([np.nanmin(o10), np.nanmin(o50)])
    data_hi = np.nanmax([np.nanmax(o10), np.nanmax(o50), np.nanmax(c10), np.nanmax(c50)])
    set_data_yticks(ax, data_lo, data_hi, YTICK_NBINS_PDF)

    ax.text(*TAG_XY_PDF, rf"$\mathbf{{{tag}}}$ {temp} K ({struct_label})",
            transform=ax.transAxes, ha="right", va="top", fontsize=FS_TAG)
    ax.text(*RW_S_XY, rf"$R_{{w}}$={rw_lo:.1f}%", transform=ax.transAxes,
            ha="right", va="top", fontsize=FS_RW)
    ax.text(*RW_L_XY, rf"$R_{{w}}$={rw_hi:.1f}%", transform=ax.transAxes,
            ha="left", va="top", fontsize=FS_RW)

# =====================================================
# MAIN PLOTTING CODE
# =====================================================
def plot_combined_rr_and_pdf():
    df = pd.read_csv(CSV_PATH)

    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI)
    outer = GridSpec(1, 2, figure=fig, wspace=WSPACE)

    gs_rr  = GridSpecFromSubplotSpec(len(RR_CONFIGS), 1, subplot_spec=outer[0], hspace=HSPACE)
    gs_pdf = GridSpecFromSubplotSpec(len(PDF_CONFIGS), 1, subplot_spec=outer[1], hspace=HSPACE)

    axes_rr  = [fig.add_subplot(gs_rr[i]) for i in range(len(RR_CONFIGS))]
    axes_pdf = [fig.add_subplot(gs_pdf[i]) for i in range(len(PDF_CONFIGS))]

    # 1. LEFT COLUMN: Rietveld Refinements
    all_q = []
    for i, (temp, struct_label) in enumerate(RR_CONFIGS):
        ax = axes_rr[i]
        rr_data = load_rr_from_csv(df, tags_rr[i], temp, struct_label)
        if rr_data is not None:
            q_vals, y_obs, y_cal, y_diff, bragg_dict = rr_data
            all_q.extend([np.min(q_vals), np.max(q_vals)])

            y_max, y_min = np.max(y_obs), np.min(y_obs)
            h = y_max - y_min

            ax.plot(q_vals, y_obs, marker='o', ms=1.5, mfc='none', mec=COLOR_MEASURED, mew=0.25,
                    color=COLOR_MEASURED, alpha=0.5, lw=0, zorder=2)
            ax.plot(q_vals, y_cal, color=COLOR_FITTED, lw=0.75, zorder=3)

            n_phases = len(bragg_dict)
            tick_height = 0.1 * h
            tick_base = y_min - 0.2 * h
            for p_idx, (phase_name, (bragg_pos, p_color)) in enumerate(bragg_dict.items()):
                t_low = tick_base - (p_idx * 0.05 * h)
                ax.vlines(bragg_pos, ymin=t_low, ymax=t_low + tick_height,
                          colors=p_color, linewidth=0.5, zorder=2)

            diff_base = tick_base - (max(n_phases, 1) * 0.05 * h) - 0.05 * h
            ax.axhline(diff_base, color='gray', linestyle='--', linewidth=0.5, zorder=1)
            ax.plot(q_vals, y_diff + diff_base, color=COLOR_DIFF, linewidth=0.55, zorder=2)

            y_zero = min(0.0, y_min)
            ax.set_ylim(min(diff_base - 0.1 * h, y_zero - 0.05 * h), y_max + 0.1 * h)
            set_data_yticks(ax, y_zero, y_max, YTICK_NBINS_RR)

            ax.text(*TAG_XY_RR, rf"$\mathbf{{{tags_rr[i]}}}$ {temp} K ({struct_label})",
                    transform=ax.transAxes, fontsize=FS_TAG, va="top", ha="right")

            if i == 0:
                add_legend(ax)

        if i < len(RR_CONFIGS) - 1:
            ax.tick_params(labelbottom=False)

    if all_q:
        q_min, q_max = min(all_q), max(all_q)
        for ax in axes_rr:
            ax.set_xlim(q_min, q_max)

    # 2. RIGHT COLUMN: Refined PDFs
    pdf_datasets = [load_pdf_from_csv(df, tags_pdf[i], t, s)
                    for i, (t, s) in enumerate(PDF_CONFIGS)]
    valid = [d for d in pdf_datasets if d is not None]
    if valid:
        r_lo = min(d[0].min() for d in valid)
        r_hi = max(d[3].max() for d in valid)
        forward_r, inverse_r = make_split_transform(r_lo, R_SPLIT, r_hi)
        xticks_r = np.unique(np.r_[np.arange(0, R_SPLIT + 1e-9, XTICKS_LO_STEP_R),
                                   np.arange(R_SPLIT, r_hi + 1e-9, XTICKS_HI_STEP_R)])

    for i, (temp, struct_label) in enumerate(PDF_CONFIGS):
        ax = axes_pdf[i]
        d = pdf_datasets[i]
        if d is not None:
            draw_refined_pdf(ax, d, tags_pdf[i], temp, struct_label, r_lo, r_hi,
                             forward_r, inverse_r, xticks_r)
            if i == 0 and LEGEND_ON_PDF:
                add_legend(ax)

        if i < len(PDF_CONFIGS) - 1:
            ax.tick_params(labelbottom=False)

    # X-Labels
    axes_rr[-1].set_xlabel(XLABEL_Q, fontsize=FS_LABEL)
    axes_pdf[-1].set_xlabel(XLABEL_R, fontsize=FS_LABEL)

    # Y-Labels
    axes_rr[len(RR_CONFIGS) // 2].set_ylabel(YLABEL_RR, fontsize=FS_LABEL, labelpad=2)
    axes_pdf[len(PDF_CONFIGS) // 2].set_ylabel(YLABEL_G2, fontsize=FS_LABEL, labelpad=2)

    fig.tight_layout()
    fig.subplots_adjust(wspace=WSPACE)

    fig.align_ylabels(axes_rr)
    fig.align_ylabels(axes_pdf)

    for ax in axes_rr + axes_pdf:
        ax.tick_params(axis='both', which='both', labelsize=FS_TICK)
        for lab in ax.get_xticklabels() + ax.get_yticklabels():
            lab.set_fontsize(FS_TICK)

    plt.savefig(OUT_PATH, dpi=DPI, bbox_inches='tight', pad_inches=0.02)
    plt.show()

if __name__ == '__main__':
    plot_combined_rr_and_pdf()