# Binding C++ to Python with pybind11, Boost.Python and cppyy

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/cpp-python-bindings-pybind11-boost-cppyy

In short: At Conf42 Python 2025, Hariharan Ragothaman compares pybind11, Boost.Python and cppyy for moving compute-heavy Python code into C++ and back.

Hariharan Ragothaman, a lead software engineer at athenahealth, gave Conf42 Python 2025 a practical guide to splitting an application between Python and C++. He compares two static binding libraries, pybind11 and Boost.Python, with dynamic binding through cppyy, and his rule of thumb is simple: move only the code that needs the speed, because every crossing between the languages has a cost.

The talk is aimed at developers who know some C++ and have never wired it to Python. It walks through real CMake projects side by side.

## Two reasons to bind: speed and teams

Performance is the obvious reason. Newer Python versions bring options such as a free-threaded build and a JIT compiler, but heavy numerical work still ends up in libraries like NumPy, scikit-learn and PyTorch, whose cores are C or C++.

The second reason is organisational and more interesting. In embedded work he has seen developers write C++ while the test team writes Python, and the two code bases need to talk. Binding is how the testers call the product code directly.

He also opens with a short reminder that the languages have drifted closer: Python type hints, `typing.List` and `TypeVar`/`Generic` look a lot like C++ signatures, vectors and templates.

## Static binding, side by side

The setup needs a C++11 compiler, Python 3 and CMake, with pybind11 and Boost.Python from a package manager or fetched by CMake. pybind11 can even be vendored as headers.

The minimal example is an `add` function. In pybind11 you declare a module with a macro, attach a docstring and expose the function; CMake builds a shared library, you add it to the Python path and `import` it. The Boost.Python version differs in syntax and setup but does the same thing. A second example exposes a `Person` class with a constructor, getters and setters, so Python code can create one and call its methods.

Both libraries go further: mapping C++ exceptions to Python exceptions, passing STL containers and iterators, and NumPy support (a NumPy header in pybind11, a submodule in Boost.Python).

## Bindings are not free

Data has to be converted between C++ objects and Python objects at every call. Hariharan notes an implementation difference: pybind11 leans heavily on smart pointers, which he says makes it slower, and he cites benchmarks he found that put Boost.Python slightly ahead. Countermeasures include using the libraries' own types directly, typed arrays such as `array_t<double>` instead of generic conversions, and smart pointers to avoid dangling references. His choice: Boost.Python if you're already in the Boost ecosystem, pybind11 if you want a light dependency.

## Packaging, and the no-compile option

For anything bigger than a demo, package the module so others can `pip install` it, using setup.py or scikit-build, and publish to PyPI or your own registry.

The last option skips compilation. cppyy, built on the Cling C++ interpreter, lets you write C++ inside a Python script and call it from the global namespace. Hariharan likes its support for templates, inheritance, callbacks and lambdas, and its zero-setup workflow. All the code is in his GitHub repository.

## Who should watch

Python developers hitting a CPU wall, and teams where C++ and Python code have to meet, will get a working starting point. If you already maintain pybind11 extensions, the cppyy section is the new part.

## Related Conf42 talks

- [Moshe Zadka: PyO3: Rust](https://www.conf42.com/Python_2023_Moshe_Zadka_pyo3_rust), the same move with Rust instead of C++.
- [Everett Pompeii: Run Fast! Catch Performance Regressions in Python](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions), so you know the native code is still paying off.
- [Ranjan Mohan: Python - best practices](https://www.conf42.com/Python_2021_Ranjan_Mohan_performance_best_practices_pep), for the speed you can get before leaving Python.

[Watch Hariharan Ragothaman's talk](https://www.conf42.com/Python_2025_Hariharan_Ragothaman_cpp_python_workloads)

[Watch the talk on YouTube](https://youtu.be/DlQQCvHFiho).

## Watch the talk

[C++ and Python: Building Robust Applications by Offloading Compute-Heavy Workloads](https://www.conf42.com/Python_2025_Hariharan_Ragothaman_cpp_python_workloads) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
