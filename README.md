Hello, World
============

A simple program, and an example of how to structure a python project. Demonstrates a basic package
file structure (using [flat layout]) and a way to define a [single package version] shared between
package metadata and program runtime.

See also: the Python Packaging User Guide at https://packaging.python.org/ offers more complete
examples and explanations.

[flat layout]: https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/
[single package version]: https://packaging.python.org/en/latest/guides/single-sourcing-package-version/

Basic usage
-----------

You can install the package using `pip` and then run the main script from the command line as
`helloworld_in_python` or import it in python via `import helloworld`:

```shell
$ cd python-helloworld/  # Dir containing this repo's root
$ pip install .
$ helloworld_in_python
Hello, world
$ helloworld_in_python --version
helloworld 0.1
$ python
>>> import helloworld
>>> helloworld.__version__
'0.1'
```

You can also try it without installing by running `python helloworld.py` in the repository root:

```shell
$ python helloworld.py
Hello, world
$ python helloworld.py --version
helloworld 0.1
```

main.py (what it does)
----------------------

The program’s primary implementation lives in `helloworld/main.py`.

In this package, there are three related pieces:

- `helloworld/main.py`: the actual CLI implementation (argument parsing + printing).
- `pyproject.toml`: registers the console script entry point:
  `helloworld_in_python = "helloworld.main:main"`
- `helloworld.py`: a convenience wrapper so you can run the program without installing;
  it simply calls `helloworld.main.main()`.

Behavior of `helloworld/main.py`
--------------------------------

`helloworld/main.py` defines a `main(argv=None)` function that:

1. Builds an `argparse.ArgumentParser` with a short description.
2. Supports:
   - `--help` (handled by argparse)
   - `--version` (prints `helloworld <version>` where the version comes from
     `helloworld.__version__`, read from `helloworld/VERSION.txt`)
3. Rejects unknown arguments (because it calls `parser.parse_args(argv[1:])`).
4. Prints:

```
Hello, world
```

5. Returns exit code `0` on success.

How to run it
-------------

### Option A: Install and use the console script (recommended)

```shell
pip install .
helloworld_in_python
```

### Option B: Run directly without installing (wrapper script)

```shell
python helloworld.py
```

### Option C: Call the module entry point function from Python

```python
from helloworld.main import main
main(["helloworld_in_python"])
```

Notes:

- The `argv` parameter is expected to look like `sys.argv` (i.e., the first element is the
  program name). If you pass `argv=None`, it will default to `sys.argv`.
- The program intentionally has no positional arguments; any extra arguments will raise an
  argparse error.
