# PDF-RABBIT

PDF-RABBIT reduces raw X-ray total scattering data to `S(Q)` and `G(r)`, with the correction parameters determined by enforcing the asymptotic limits of the structure factor, and refines structural models against the PDF using Q-dependent scattering weights ([arXiv:2612.05344](https://arxiv.org/abs/2612.05344)).

Developed in the Laboratory of Structural Inorganic Chemistry, Graduate School
of Engineering, Hokkaido University, under the supervision of Professor Akira
Miura.

---

**Documentation: [pdf-rabbit.readthedocs.io](https://pdf-rabbit.readthedocs.io)**

---

## Installation

PDF-RABBIT is distributed as a compiled wheel. It is tested with Anaconda on
**CPython 3.14**, 64-bit, on Linux and Windows. Other Python distributions
are untested.

| Platform | Wheel |
|---|---|
| Linux, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` |
| Windows, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp314-cp314-win_amd64.whl` |
| macOS, ARM | not released yet |

`manylinux_2_17` means any x86_64 Linux with glibc 2.17 or newer, RHEL 7
onward.

### 1. Create the environment

Install [Anaconda](https://www.anaconda.com/download) or
[Miniconda](https://docs.conda.io/projects/miniconda/), then:

```bash
conda create -n pdf-rabbit-v1 python=3.14
conda activate pdf-rabbit-v1
```

PDF-RABBIT needs its own environment. Python 3.14 is not optional: a wheel is
built for one Python version and `pip` refuses it on any other.

### 2. Install the wheel

Download the wheel for your platform from [`dist/`](./dist), then, with the
environment active:

**Linux**

```bash
pip install ./pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
```

**Windows**

```powershell
pip install .\pdf_rabbit-1.0-cp314-cp314-win_amd64.whl
```

NumPy, SciPy, Matplotlib, pymatgen, lmfit, xraydb, tabulate and JupyterLab
are installed with it. The OpenMP runtime is inside both wheels, so nothing
else is needed.

### 3. Check it

```bash
python -c "import pdf_rabbit; print(pdf_rabbit.__version__)"
```

Expected: `1.0`

If `pip` answers `is not a supported wheel on this platform`, the environment
is not Python 3.14 or the wheel is for another operating system. Run
`pip debug --verbose` and compare the tag in the file name with the list under
"Compatible tags".

### 4. Register the notebook kernel

JupyterLab comes with the package. Name the environment's kernel so it can be
chosen from any notebook, including one started from Anaconda's base
environment:

```bash
python -m ipykernel install --user --name pdf-rabbit --display-name "PDF-RABBIT"
```

Then `jupyter lab`, and pick **PDF-RABBIT** as the kernel.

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

Please update the citation once the peer-reviewed version appears.

---

## License

PDF-RABBIT is distributed free of charge under the Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License
([CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)).
See [LICENSE](LICENSE) for the complete terms and conditions.
