# Source Data and Figure Reproduction Scripts

| Source Data | Description | Command | Output |
| :--- | :--- | :--- | :--- |
| `Figure_1.csv` | Residual error correction for $\mathrm{CeO_2}$. | `python plot_fig_1.py` | `Figure_1.pdf` |
| `Figure_2.csv` | $Q$ dependence of the calculated PDF. | `python plot_fig_2.py` | `Figure_2.pdf` |
| `Figure_3.csv` | Measurement-time dependence of the PDF. | `python plot_fig_3.py` | `Figure_3.pdf` |
| `Figure_4.csv` | Small-box refinement of PDFs obtained with a 1 s measurement time. | `python plot_fig_4.py` | `Figure_4.pdf` |
| `Figure_5.csv` | Local structure analysis of YAG. | `python plot_fig_5.py` | `Figure_5.pdf` |
| `Figure_6.csv` | Refined pairwise PDFs of cubic and trigonal YAG. | `python plot_fig_6.py` | `Figure_6.pdf` |
| `Figure_7.csv` | Temperature-dependent phase transition of $\mathrm{Ag_2S}$. | `python plot_fig_7.py` | `Figure_7.pdf` |
| `Figure_8.csv` | Temperature-dependent partial PDFs and refined local structures. | `python plot_fig_8.py` | `Figure_8.pdf` |

## Data Format

* **File Format:** UTF-8 encoded, comma-separated `.csv` files with a single header row and no index column.
* **Column Naming:** Headers follow `Panel_<label>_<Sample/Condition>_<Quantity>_<Unit>` (e.g., `Panel_a_CeO2_BL04B2_1s_G_Ainv2`), mapping each curve to its subplot and physical quantity.
* **Units:** Suffixes denote physical units: `_A` ($\mathrm{\AA}$), `_A2` ($\mathrm{\AA^2}$), `_Ainv` ($\mathrm{\AA^{-1}}$), `_Ainv2` ($\mathrm{\AA^{-2}}$), `_1e3CPS` ($\times 10^3\;\mathrm{counts\;s^{-1}}$), and `_deg` (degrees $2\theta$); dimensionless quantities omit a unit suffix.

## How to Reproduce the Figures

1. Download the `source_data` folder (or repository) containing the `.csv` files and `.py` scripts.

2. Navigate to the `source_data` directory:
   
```bash
   cd source_data
   
```

3. Run a figure script using the command listed in the table above (e.g., for Figure 1):
   
```bash
   python plot_fig_1.py
   
```

## Requirements

* Python 3.15 or later

Install the required packages via `pip`:

```bash
pip install numpy pandas matplotlib
```
