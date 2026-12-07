# PDF-RABBIT

PDF-RABBIT turns raw X-ray total scattering data into `S(Q)` and `G(r)`, and refines structural models against them. The correction parameters are obtained by optimization under physical constraints.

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
(RHEL 7 onward). The OpenMP runtime is inside the wheel, so nothing else is
needed:

```bash
pip install ./pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
```

**Windows** — 64-bit:

```powershell
pip install .\pdf_rabbit-1.0-cp314-cp314-win_amd64.whl
```

The Windows build needs the
[Microsoft Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe)
for its OpenMP runtime. Most machines already have it; install it if the
import fails with `DLL load failed`.

Either way NumPy, SciPy, Matplotlib, pymatgen, lmfit, xraydb and tabulate are
installed along with it. Then check:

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

## Quick start

Everything public is available from the top level:

```python
import pdf_rabbit as pr

# data reduction: raw intensities -> corrections -> S(Q)/F(Q) -> G(r)
rabbit = pr.PdfRabbit(...)

# structure modeling and refinement
structure  = pr.PDFStructure('CeO2.cif')
calculator = pr.PDFCalculatorF0(structure, qmax=37.6, rmin=0.01, rmax=101, rstep=0.01)
refiner    = pr.PDFRefiner(calculator=calculator, obs_G='CeO2.dat', rmin=1, rmax=100)
```

The two halves of the package can also be used separately:

```python
from pdf_rabbit.get_pdf import GetSF, SFOptimizer, XrayDataProcessor
from pdf_rabbit.fit_pdf import PDFStructure, PDFCalculatorF0, PDFRefiner
```

`numpy` and `matplotlib.pyplot` come along as `pr.np` and `pr.plt`, so a
script needs no further imports.

Worked examples and the full reference are in the
[documentation](https://pdf-rabbit.readthedocs.io) and under
[`docs/`](./docs) in this repository.

---

## License

PDF-RABBIT is distributed free of charge under the Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License
([CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)).
See [LICENSE](LICENSE) for the complete terms and conditions.

---

## Citation

A peer-reviewed publication and DOI will be released in due course. Users are encouraged to update citations once the formal publication becomes available.
