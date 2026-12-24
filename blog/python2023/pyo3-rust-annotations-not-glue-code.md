# PyO3 turns Rust into a Python module with annotations, not glue code

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/pyo3-rust-annotations-not-glue-code

In short: Moshe Zadka (Twisted) at Conf42 Python 2023 on wrapping Rust for Python with PyO3 and maturin - prototype in Python, move hot paths to Rust

Writing a Python extension used to mean C, reference counting and a long afternoon. At Conf42 Python 2023, Moshe Zadka, Principal Engineer and long-time Twisted contributor, shows the PyO3 route instead: you keep your Rust code, sprinkle a few attributes on it, run maturin, and `import` the result like any other module. Moshe Zadka said at Conf42 Python 2023: "Using rust in Python is surprisingly easy."

It is a short, code-first talk built around one deliberately small example, which is exactly why it works as a first look at PyO3.

## Why would a Python developer want Rust at all?

Zadka's pitch for Rust is a rare combination: a low-level language with zero-cost abstractions that is also memory safe. Sometimes, as he puts it, the "algorithm needs to go vroom", and that algorithm often runs on untrusted data. His prototypical case is low-level parsing of some new, odd format: no high-level library exists yet, so you go byte by byte, and you want that loop to be both fast and incapable of turning bad input into a security issue.

Python sits at the other end. It is easy to start, supports tight iteration loops, and then hits a speed cap. Rust is fast and safe but has a learning curve (mutable references, then the borrow checker and lifetimes) that makes it awkward for prototyping, because every interface change also means changing the types.

## The toy example: does a character appear more than N times?

To stay on the slides, the demo is a counter. Given a character and a threshold, it answers whether the character appears at least that many times, optionally resetting the count on spaces or newlines. The twist is that it only needs a yes or no, so it can stop as soon as the threshold is hit instead of reading the whole input.

The Rust side is plain: an enum `Reset` with `NewlinesReset`, `SpacesReset` and `NoReset`, a `Counter` struct holding `what`, `min_number` and `reset`, and a `has_count` method that loops over `data.chars()`. The helpers show off Rust features a Python developer will enjoy reading: a `match` on a tuple of (character, reset mode) decides when to zero the count, and `&mut u64` at both the call site and the signature makes it obvious which function may change the counter. Zadka is upfront that the code style and API are shaped to fit slides, not to be best practice.

## Wrapping it: attributes in the Rust file, nothing else

The PyO3 part is the punchline. There is no separate Python wrapper and no glue layer; the wrapping lives inline in the Rust source, so the binding changes whenever the code does.

- `use pyo3::prelude::*;` pulls in what you need.
- `#[pyclass]` on the enum, plus `#[derive(Clone)]` and `#[derive(Copy)]`, because PyO3 needs to copy it and there is only one sensible way to do that.
- `#[pyclass]` on the struct and `#[pymethods]` on its `impl`, with a `#[new]` constructor so Python can create a `Counter`.
- A `#[pymodule]` function that adds both classes and returns `Ok(())`, where the `?` turns a registration failure into a Python exception.

If the Rust code is someone else's, you write a thin Rust layer of your own around it and decorate that.

## Building it with maturin

`maturin develop` is the equivalent of `pip install -e` into the current virtual environment (rerun it after changes; it is fast). `maturin build` produces a wheel, including a manylinux one, though it is CPU-specific: supporting more architectures and operating systems means building on each. From Python it is then `import counter`, `counter.Counter('c', 3, counter.Reset.NewlinesReset)`, and `has_count` returns `True` for three c's on one line and `False` when a newline sits between them.

Zadka skips benchmarks on purpose, saying measurements were beyond the scope of the talk, but argues that an equivalent pure-Python loop would be much slower, and that the Rust version cannot hit an out-of-bounds error or a memory bug.

## Who should watch

Python developers who have a hot loop, a parser, or a Rust crate they would like to call, and who want to see how little ceremony the binding takes. Expect one worked example end to end, not a performance study. The workflow he lands on is the useful part: prototype in Python, move the bottlenecks to Rust.

## Related Conf42 talks

- Tim McNamara on [getting the most out of zero-cost abstractions](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions) at Conf42 Rustlang 2022.
- Dmitry Kudryavtsev on [speeding up Node.js with Rust](https://www.conf42.com/Rustlang_2022_Dmitry_Kudryavtsev_supercharge_nodejs), the same idea for JavaScript.
- Everett Pompeii on [catching performance regressions](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions) at Conf42 Python 2023, for when you want proof that the Rust port paid off.

[Watch Moshe Zadka's talk](https://www.conf42.com/Python_2023_Moshe_Zadka_pyo3_rust)

[Watch the talk on YouTube](https://youtu.be/Z3dZ-LzS8Gc).

## Watch the talk

[PyO3: Rust <3 Python](https://www.conf42.com/Python_2023_Moshe_Zadka_pyo3_rust) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
