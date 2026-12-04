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

| Platform | Wheel |
|---|---|
| Linux, Intel/AMD 64-bit | `pdf_rabbit-1.0-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.whl` |

This is the only build released so far. `manylinux_2_17` means it runs on any
x86_64 Linux with glibc 2.17 or newer -- RHEL 7 and later -- and the OpenMP
runtime is inside the wheel, so nothing else has to be installed.

Builds for Windows, macOS and ARM are not available yet. On those platforms,
compile from source: `BUILD.md` in the source tree has the per-OS
instructions.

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
