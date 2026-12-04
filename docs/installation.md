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

## Which platforms

| Platform | Status |
|---|---|
| Linux, Intel/AMD 64-bit | released -- `manylinux_2_17`, so glibc 2.17 and newer (RHEL 7 onward) |
| Windows, macOS, ARM | not released yet |

The file to download is

    pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl

A wheel is tied to one Python version and one platform, which is what the tag
in its file name records: `cp314` is CPython 3.14, and the rest names the
operating system and the processor.

---

## Installing

Download the wheel for your platform from the
[Releases page](https://github.com/Rana-Phy/PDF-RABBIT/releases), then install
it into the environment you made above.

```bash
conda activate pdf-rabbit
pip install ./pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl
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

## OpenMP

The parallel kernels are built against OpenMP, and the runtime is inside the
wheel -- `pdf_rabbit.libs/libgomp...so` -- so nothing has to be installed
alongside it. A build made for another platform would need its own: the
Visual C++ redistributable on Windows, `brew install libomp` on macOS.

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
