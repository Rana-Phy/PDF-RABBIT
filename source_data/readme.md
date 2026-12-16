
# Source Data and Figure Reproduction Scripts

This folder contains the underlying numerical source data (`Figure_*.csv`), standalone plotting scripts (`plot_fig_*.py`), and reference output figures (`Figure_*.pdf`) for reproducing all main figures in the manuscript.

## Directory Contents

| Figure | Source Data | Plotting Script | Command | Reference Output | Description |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Figure 1** | `Figure_1.csv` | `plot_fig_1.py` | `python plot_fig_1.py` | `Figure_1.pdf` | Background-corrected structure functions $S_o(Q)$, $S_a(Q)$, $S_{am}(Q)$, thermal diffuse scattering baseline $S^{\mathrm{TDS}}_{bk}(Q)$, and reduced structure functions $F(Q)$ |
| **Figure 2** | `Figure_2.csv` | `plot_fig_2.py` | `python plot_fig_2.py` | `Figure_2.pdf` | $Q$-dependent X-ray scattering weights $w_{\alpha\beta}(Q)$ and PDF refinements of $\mathrm{CeO_2}$ comparing the $Q=0$ approximation against $Q$-dependent weights |
| **Figure 3** | `Figure_3.csv` | `plot_fig_3.py` | `python plot_fig_3.py` | `Figure_3.pdf` | Time-resolved reduced pair distribution functions $G(r)$ across exposure times for $\mathrm{CeO_2}$, $\mathrm{ZnO}$, and $\mathrm{Ti}$ measured at BL04B2 and BL13XU |
| **Figure 4** | `Figure_4.csv` | `plot_fig_4.py` | `python plot_fig_4.py` | `Figure_4.pdf` | Real-space PDF refinements ($r = 1\text{–}50\;\mathrm{\AA}$) for 1 s exposures of $\mathrm{Ni}$, $\mathrm{Ti}$, $\mathrm{W}$, $\mathrm{CeO_2}$, $\mathrm{ZnO}$, and $\mathrm{TiO_2}$ |
| **Figure 5** | `Figure_5.csv` | `plot_fig_5.py` | `python plot_fig_5.py` | `Figure_5.pdf` | Multi-range PDF refinements ($1.25\text{–}100\;\mathrm{\AA}$) of $\mathrm{Y_3Al_5O_{12}}$ (YAG) in cubic ($Ia\bar{3}d$) and trigonal ($R\bar{3}$) symmetries |
| **Figure 6** | `Figure_6.csv` | `plot_fig_6.py` | `python plot_fig_6.py` | `Figure_6.pdf` | Manuscript Figure 6 source data and plotting script |
| **Figure 7** | `Figure_7.csv` | `plot_fig_7.py` | `python plot_fig_7.py` | `Figure_7.pdf` | Temperature-dependent Rietveld XRD refinements and split-range PDF refinements of $\mathrm{Ag_2S}$ ($300\text{–}475\;\mathrm{K}$) |
| **Figure 8** | `Figure_8.csv` | `plot_fig_8.py` | `python plot_fig_8.py` | `Figure_8.pdf` | Temperature-dependent total $g_{\mathrm{obs}}(r)$ and partial pair distribution functions ($\mathrm{Ag\text{-}S}$, $\mathrm{Ag\text{-}Ag}$, $\mathrm{S\text{-}S}$) of monoclinic $\mathrm{Ag_2S}$ ($300\text{–}475\;\mathrm{K}$) |

## Requirements

* Python 3.8 or later
* `numpy`
* `pandas`
* `matplotlib`

Install the required packages via `pip`:

```bash
pip install numpy pandas matplotlib
