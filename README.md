# PDF-RABBIT

PDF-RABBIT turns raw X-ray total scattering data into `S(Q)` and `G(r)`, and refines structural models against them. The correction parameters are obtained by optimization under physical constraints.

Developed in the Laboratory of Structural Inorganic Chemistry, Graduate School of Engineering, Hokkaido University, under the supervision of Professor Akira Miura.

---

**Documentation: [pdf-rabbit.readthedocs.io](https://pdf-rabbit.readthedocs.io)**

---

## Installation

PDF-RABBIT needs **CPython 3.14**. If your current environment runs a
different version, make a dedicated one:

```bash
conda create -n pdf-rabbit python=3.14
conda activate pdf-rabbit
```

### From a downloaded wheel (GitHub Releases)

A wheel is built for one Python version and one platform, and the tag in its
file name says which: `cp314` is CPython 3.14, and the part after it names the
operating system and processor. `pip` refuses a wheel whose tag does not match
the interpreter you run it with, so pick the matching row.

| Platform | Wheel to download | Tested |
|---|---|---|
| Linux, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp314-cp314-manylinux_2_28_x86_64.whl` | yes |
| Linux, ARM 64-bit | `pdf_rabbit-1.0-cp314-cp314-manylinux_2_28_aarch64.whl` | not tested |
| Windows, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp314-cp314-win_amd64.whl` | not tested |
| Windows, ARM 64-bit | `pdf_rabbit-1.0-cp314-cp314-win_arm64.whl` | not tested |
| macOS, Apple silicon (M1 and later) | `pdf_rabbit-1.0-cp314-cp314-macosx_14_0_arm64.whl` | not tested |
| macOS, Intel | `pdf_rabbit-1.0-cp314-cp314-macosx_13_0_x86_64.whl` | not tested |

Only the Linux Intel/AMD 64-bit wheel has been run and verified against
reference data. The others are produced by the same build and are expected to
behave identically, but they have not been exercised on their own hardware. If
one of them misbehaves, please report it by opening an issue.

**Linux and macOS**

```bash
conda activate pdf-rabbit
pip install ./pdf_rabbit-1.0-cp314-cp314-manylinux_2_28_x86_64.whl
```

**Windows (PowerShell or Anaconda Prompt)**

```powershell
conda activate pdf-rabbit
pip install .\pdf_rabbit-1.0-cp314-cp314-win_amd64.whl
```

Substitute the file name you downloaded. Dependencies are resolved and
installed automatically.

If `pip` answers `is not a supported wheel on this platform`, the tag does not
match your interpreter. Check what it expects with:

```bash
pip debug --verbose
```

and compare the list it prints under "Compatible tags" with the tag in the
file name.

### macOS: OpenMP runtime

The parallel kernels are built against OpenMP. Linux and Windows wheels carry
what they need; on macOS the runtime is a separate library:

```bash
brew install libomp
```

### Checking the installation

```bash
python -c "import pdf_rabbit; print(pdf_rabbit.__version__)"
```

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
