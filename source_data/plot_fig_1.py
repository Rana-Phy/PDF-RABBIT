import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

HERE     = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "Figure_1.csv")
OUT_PDF  = os.path.join(HERE, "Figure_1.pdf")

df = pd.read_csv(CSV_PATH)
Q  = df["Q_Ainv"].to_numpy()
u2 = df["u2_m_A2"].dropna().iloc[0]

# === PARAMETERS ===
xlim = (min(Q), max(Q))
ylim_S = (-1.25, 5)
lw = 0.85
lw_bk = 1.5
fontsize = 8.5
legend_fontsize = 8.5

c_o = 'k'
c_a = 'k'
c_am = 'k'
c_base = 'g'

line_1 = np.ones_like(Q)
line_0 = np.zeros_like(Q)

# === PLOT ===
plt.rcParams.update({'font.size': fontsize, 'axes.labelsize': fontsize,
                     'xtick.labelsize': fontsize, 'ytick.labelsize': fontsize,
                     'lines.linewidth': lw})

fig, axes = plt.subplots(4, 1, figsize=(3.87, 3.5*2), sharex=True,
                         gridspec_kw={'hspace': 0})

axes[0].plot(Q, df["S_o"].to_numpy(), c=c_o)
axes[0].plot(Q, line_1, lw=lw_bk, c=c_base, label='$S(Q)=1$')
axes[0].plot(Q, df["S_TDS_bk"].to_numpy(), lw=lw_bk, c='r', label='$S^{TDS}_{bk}(Q)$; ' f'[$\\langle u^2 \\rangle$ = {u2:.3f} Å$^2$]')
axes[0].set_ylim(ylim_S)
axes[0].set_ylabel('$S_o(Q)$')


axes[1].plot(Q, df["S_a"].to_numpy(), c=c_a)
axes[1].plot(Q, line_1, lw=lw_bk, c=c_base, label='$S(Q)=1$')
axes[1].set_ylim(ylim_S)
axes[1].set_ylabel('$S_{a}(Q)$')


axes[2].plot(Q, df["S_am"].to_numpy(), c=c_am)
axes[2].plot(Q, line_1, lw=lw_bk, c=c_base, label='$S(Q)=1$')
axes[2].set_ylim(ylim_S)
axes[2].set_ylabel('$S_{am}(Q)$')
axes[2].plot(Q, df["S_TDS_bk"].to_numpy(), lw=lw_bk, c='r', label='$S^{TDS}_{bk}(Q)$; ' f'[$\\langle u^2 \\rangle$ = {u2:.3f} Å$^2$]')
axes[2].legend(fontsize=legend_fontsize, frameon=True, framealpha=0.8, loc='upper center')

axes[3].plot(Q, df["F_o_Ainv"].to_numpy(), c='c', label='$F_o(Q)$')
axes[3].plot(Q, df["F_am_Ainv"].to_numpy(), c=c_am, label='$F_{am}(Q)$')
axes[3].plot(Q, line_0, lw=lw_bk, c='g', label='$F(Q)=0$')
axes[3].yaxis.set_major_formatter(FuncFormatter(lambda v, p: f'{v/100:g}'))
axes[3].set_ylabel('$F(Q)$ ($\\times 10^{2}$ Å$^{-1}$)')
axes[3].set_xlabel('$Q$ (Å$^{-1}$)')
axes[3].legend(fontsize=legend_fontsize, frameon=True, framealpha=1, loc='upper center')

for ax, lab in zip(axes, ['(a)', '(b)', '(c)', '(d)']):
    ax.text(0.97, 0.93, lab, transform=ax.transAxes, ha='right', va='top',
            fontweight='bold', fontsize=10)

axes[0].set_xlim(xlim)
fig.align_ylabels(axes)

fig.savefig(OUT_PDF, bbox_inches='tight', dpi=600)
plt.show()