# PDF-RABBIT

PDF-RABBIT reduces raw X-ray total scattering data to the structure factor `S(Q)` and the reduced pair distribution function `G(r)`, with the correction parameters determined by enforcing the asymptotic limits of `S(Q)`, and refines structural models against `G(r)` using Q-dependent scattering weights ([arXiv:2612.05344](https://arxiv.org/abs/2612.05344)).

Developed in the Laboratory of Structural Inorganic Chemistry, Graduate School
of Engineering, Hokkaido University, under the supervision of Professor Akira
Miura.

---

**Documentation: [pdf-rabbit.readthedocs.io](https://pdf-rabbit.readthedocs.io)**

---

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
