# PDF-RABBIT

PDF-RABBIT turns raw X-ray total scattering data into `S(Q)` and `G(r)`, and refines structural models against them. The correction parameters are obtained by optimization under physical constraints. The method is described in [arXiv:2612.05344](https://arxiv.org/abs/2612.05344).

Developed in the Laboratory of Structural Inorganic Chemistry, Graduate School of Engineering, Hokkaido University, under the supervision of Professor Akira Miura.

---

**Documentation: [pdf-rabbit.readthedocs.io](https://pdf-rabbit.readthedocs.io)**

---

## Installation

PDF-RABBIT is distributed as a compiled wheel and needs **CPython 3.14**:

```bash
conda create -n pdf-rabbit python=3.14
conda activate pdf-rabbit
```

The wheels are in [`dist/`](./dist) in this repository, and on the
[Releases](../../releases) page.

**Linux** — `manylinux_2_17`, so any x86_64 Linux with glibc 2.17 or newer
(RHEL 7 onward):

```bash
pip install ./pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
```

**Windows** — 64-bit:

```powershell
pip install .\pdf_rabbit-1.0-cp314-cp314-win_amd64.whl
```

The OpenMP runtime is inside both wheels, so nothing else has to be
installed. NumPy, SciPy, Matplotlib, pymatgen, lmfit, xraydb and tabulate
come along with the package. Then check:

```bash
python -c "import pdf_rabbit; print(pdf_rabbit.__version__)"
```

### Which platforms

| Platform | Status |
|---|---|
| Linux, Intel/AMD 64-bit | released |
| Windows, Intel/AMD 64-bit | released |
| macOS, ARM | not released yet |

A wheel is tied to one Python version and one platform, which is what the tag
in its file name records, and `pip` refuses one that does not match the
interpreter. If it answers `is not a supported wheel on this platform`, run
`pip debug --verbose` and compare the tag in the file name with the list it
prints under "Compatible tags" — the usual cause is a Python other than 3.14.

---

## License

PDF-RABBIT is distributed free of charge under the Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License
([CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)).
See [LICENSE](LICENSE) for the complete terms and conditions.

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
