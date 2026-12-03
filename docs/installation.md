# Installation

PDF-RABBIT is released as compiled binary wheels. Every module of the package
is built as a C extension, so an installed copy contains binaries and no
readable Python source.

PDF-RABBIT needs **CPython 3.14**. If your current environment runs a
different version, make a dedicated one:

```bash
conda create -n pdf-rabbit python=3.14
conda activate pdf-rabbit
```

---

## Choosing the right wheel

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

---

## Installing

Download the wheel for your platform from the
[Releases page](https://github.com/Rana-Phy/PDF-RABBIT/releases), then install
it into the environment you made above.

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

Substitute the file name you downloaded.

## Dependencies

The wheel declares what it needs, so `pip` installs these for you:

| Package | Used for |
|---|---|
| NumPy | arrays throughout |
| SciPy | optimization, interpolation, FFT |
| Matplotlib | every plot |
| pymatgen | CIF reading, symmetry |
| lmfit | the parameter model and the alternative fitting engines |
| xraydb | atomic scattering factors, absorption |
| tabulate | the printed tables |

## macOS: OpenMP runtime

The parallel kernels are built against OpenMP. The Linux and Windows wheels
carry what they need; on macOS the runtime is a separate library:

```bash
brew install libomp
```

---

## Checking the installation

```bash
python -c "import pdf_rabbit; print(pdf_rabbit.__version__)"
```

## If pip refuses the wheel

`is not a supported wheel on this platform` means the tag does not match your
interpreter. Ask pip what it expects:

```bash
pip debug --verbose
```

and compare the list it prints under **Compatible tags** with the tag in the
file name. The usual causes are a Python version other than 3.14, or a wheel
downloaded for the wrong operating system or processor.
