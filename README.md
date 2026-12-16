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
# PDF-RABBIT

## Installation

Tested with Anaconda on CPython 3.15, 64-bit, on Linux and Windows.

| Platform | Wheel |
|---|---|
| Linux, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` |
| Windows, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp315-cp315-win_amd64.whl` |
| macOS, ARM | not released yet |

### 1. Create the environment

**Linux**

```bash
conda create -n pdf-rabbit-lin python=3.15
conda activate pdf-rabbit-lin
```

**Windows**

```powershell
conda create -n pdf-rabbit-win python=3.15
conda activate pdf-rabbit-win
```

### 2. Install the wheel

Download the wheel for your platform from [`dist/`](./dist).

**Linux**

```bash
pip install ./pdf_rabbit-1.0-cp315-cp315-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
```

**Windows**

```powershell
pip install .\pdf_rabbit-1.0-cp315-cp315-win_amd64.whl
```

NumPy, SciPy, Matplotlib, pymatgen, lmfit, xraydb, xraylib, tabulate,
Jupyter Notebook and PyQt6 are installed with it, so `jupyter notebook` and
`plt.show()` work straight away.

### 3. Check it

```bash
python -c "import pdf_rabbit; print(pdf_rabbit.__version__)"
```

Expected: `1.0`

### 4. Register the notebook kernel

**Linux**

```bash
python -m ipykernel install --user --name pdf-rabbit-lin --display-name "PDF-RABBIT"
```

**Windows**

```powershell
python -m ipykernel install --user --name pdf-rabbit-win --display-name "PDF-RABBIT"
```

Then `jupyter notebook`, and pick **PDF-RABBIT** as the kernel.

---

## Citation

Rana Hossain, Koji Ohara, Koki Muraoka, Satoshi Hiroi, Maxence Vigier,
Michael J. Pitcher and Akira Miura,
*Overcoming the tradeoff between time-resolution and reliability in local
structure determination*, arXiv:2612.05344 (2026).
[doi.org/10.48550/arXiv.2612.05344](https://doi.org/10.48550/arXiv.2612.05344)

```bibtex
@misc{pdfrabbit2026,
  title  = {Overcoming the tradeoff between time-resolution and reliability
            in local structure determination},
  author = {Hossain, Rana and Ohara, Koji and Muraoka, Koki and Hiroi, Satoshi
            and Vigier, Maxence and Pitcher, Michael J. and Miura, Akira},
  year   = {2026},
  eprint = {2612.05344},
  archivePrefix = {arXiv},
  primaryClass  = {cond-mat.mtrl-sci},
  doi    = {10.48550/arXiv.2612.05344}
}
```

---

## License

PDF-RABBIT is distributed free of charge under the Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License
([CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)).

| | |
|---|---|
| Permitted | academic and other non-commercial research, teaching, publishing results obtained with it, and passing the unmodified wheel to others |
| Required | credit the authors, cite [arXiv:2612.05344](https://arxiv.org/abs/2612.05344), and state the licence |
| Not permitted | commercial use of any kind, including selling it, charging for access to it, bundling it into a paid product or service, and research carried out for commercial advantage — and distributing a modified or derived version |
| Commercial use | available by separate agreement: write to the corresponding authors for written permission |

See [LICENSE](LICENSE) for the complete terms and conditions.
