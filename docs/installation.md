# Installation

PDF-RABBIT is released as compiled binary wheels. Every module of the package
is built as a C extension, so an installed copy contains binaries and no
readable Python source.

PDF-RABBIT needs **CPython 3.14**. If your current environment runs a
different version, make a dedicated one:

On Linux:

```bash
conda create -n pdf-rabbit-lin python=3.14
conda activate pdf-rabbit-lin
```

On Windows:

```powershell
conda create -n pdf-rabbit-win python=3.14
conda activate pdf-rabbit-win
```

---

## Which platforms

| Platform | Wheel |
|---|---|
| Linux, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` |
| Windows, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp314-cp314-win_amd64.whl` |
| macOS, ARM | not released yet |

`manylinux_2_17` means any x86_64 Linux with glibc 2.17 or newer, RHEL 7
onward.

A wheel is tied to one Python version and one platform, which is what the tag
in its file name records: `cp314` is CPython 3.14, and the rest names the
operating system and the processor.

---

## Installing

Download the wheel for your platform from
[`dist/`](https://github.com/Rana-Phy/PDF-RABBIT/tree/main/dist) or the
[Releases page](https://github.com/Rana-Phy/PDF-RABBIT/releases), then install
it into the environment you made above.

```bash
conda activate pdf-rabbit-lin
pip install ./pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
```

On Windows:

```powershell
conda activate pdf-rabbit-win
pip install .\pdf_rabbit-1.0-cp314-cp314-win_amd64.whl
```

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
| JupyterLab | notebooks, where the worked examples are meant to be run |

## OpenMP

The parallel kernels are built against OpenMP, and its runtime travels inside
both wheels: `libgomp` on Linux, `vcomp140.dll` on Windows. Nothing has to be
installed alongside them.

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
