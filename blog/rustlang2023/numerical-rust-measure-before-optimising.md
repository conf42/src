# Numerical Rust is fast by default. Measure before you make it faster

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/numerical-rust-measure-before-optimising

In short: Felipe Zapata (Altas Technologies) at Conf42 Rustlang 2023 on a workflow for numerical Rust, from MVP to perf, criterion, proptest and Maturin

The most expensive line in a numerical codebase is the one somebody optimised on a hunch. At Conf42 Rustlang 2023, [Felipe Zapata](https://www.conf42.com/Rustlang_2023_Felipe_Zapata_numerical_applications), Software Engineer at Altas Technologies, lays out a workflow for numerical applications in Rust: start correct, profile, benchmark, then optimise, and lean on battle-tested libraries for anything harder than a few lines.

He comes at it from scientific simulation, with a background in physical chemistry, and has written numerical code in C, Haskell, Fortran, Python and Rust before moving to autonomous trading systems in Rust and Python. His philosophy for dealing with messy real-world problems is one of the better lines of the event: "I firmly believe that intelligence is just a robust methodology to recursively improve upon my stupidity," Felipe Zapata said at Conf42 Rustlang 2023.

## Why Rust for number crunching?

Speed and the ownership model, yes, but he calls the tooling Rust's killer feature. Anyone who has built Fortran or C++ projects knows CMake, and next to it Cargo is light years ahead. The abstract puts it more memorably, asking whether you'd rather sell kombucha than use CMake again.

## Step one is a boring MVP

The general algorithm starts from a correct but probably slow version, often a Python prototype from a research team, and turns it into a Rust MVP in baby steps:

- Run Clippy, which suggests more performant patterns.
- Don't fight the borrow checker. Before scattering references and removing clones, write correct, readable code. Humans are bad at guessing where the time goes.
- Use battle-tested libraries for performance-critical operations.

Then decide whether it's fast enough. Sometimes it is, or throwing hardware at it is fine.

## Profile, then benchmark, then optimise

If not, measure. Felipe Zapata uses perf on Linux and visualises its output as flame graphs. He explains how to read them: they come from stack sampling, common frames are merged, and bar width is time spent in that call, while the x axis is not time at all.

Benchmarking comes next, with criterion, which gives statistical confidence on the size of an improvement or regression. His toy example benchmarks a one-dimensional convolution on arrays of 100 Gaussian random numbers: set a baseline, change the code, rerun. The first change gave a meagre 2.5% improvement and the second none. The warning that comes with it is worth the talk: benchmarks assume an otherwise idle machine. "if you just stop Spotify, for instance, you will see an increase in performance of 15%." Run them on a separate VM or box.

His three most important optimisations are choosing the right algorithm, choosing the right algorithm, and asking someone else to check you chose the right algorithm. After that come the smaller ones: preallocate vectors with `Vec::with_capacity`, swap HashMap's default cryptographic hash for a non-cryptographic one, and read the Rust Performance Book.

## Testing numbers is its own job

He suggests three complementary strategies. Let an LLM generate unit tests, which he finds fantastic for this. Hunt for edge cases that cause numerical instability. And use property testing with proptest, inspired by Python's Hypothesis: his example generates random float vectors of length 0 to 1,000 and checks that a min function's result is no larger than every element and a max function's result no smaller, with proptest shrinking any failure to a minimal case.

A footnote on floating point: rounding errors are always there and they accumulate, so read what numerical analysis says about your algorithm, and use rust_decimal for financial calculations.

## Build or borrow?

His rule of thumb: for anything other than trivial algorithms, use a third-party library, even one written in C or C++. Implementing an algorithm yourself is a great way to learn it, but well-known libraries have been through many cycles of errors and fixes. His favourite crates: the ndarray family, Rayon for data parallelism, Polars, rustc-hash, approx for comparing floats, and ordered_float.

Finally, bring Rust to the people writing the numerics. Most quants, scientists and engineers write Python, and Maturin makes it easy to ship Rust as Python modules, which he calls a win-win for both communities.

## Who should watch

Scientists, quants and engineers moving numerical code from Python, Fortran or C++ to Rust, and anyone who benchmarks on a laptop with a browser and music open.

## Related Conf42 talks

- Prabhat on [handling floating point challenges with Rust](https://www.conf42.com/Rustlang_2023_Prabhat_handling_floating_point_challenges), also at Conf42 Rustlang 2023.
- Moshe Zadka on [PyO3 and Rust](https://www.conf42.com/Python_2023_Moshe_Zadka_pyo3_rust) at Conf42 Python 2023.
- Lei Xu on [LanceDB's hand-tuned SIMD in Rust](https://www.conf42.com/Rustlang_2023_Lei_Xu_lancedb_oss_serverless_vector_db), also at Conf42 Rustlang 2023.

[Watch Felipe Zapata's talk](https://www.conf42.com/Rustlang_2023_Felipe_Zapata_numerical_applications)

[Watch the talk on YouTube](https://youtu.be/4MKQmnfWAzs).

## Watch the talk

[Using Rust for Numerical Applications](https://www.conf42.com/Rustlang_2023_Felipe_Zapata_numerical_applications) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
