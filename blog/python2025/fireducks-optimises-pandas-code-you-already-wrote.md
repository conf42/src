# FireDucks speeds up the pandas code you already wrote

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/fireducks-optimises-pandas-code-you-already-wrote

In short: Sourav Saha of NEC at Conf42 Python 2025 on FireDucks, a lazy, JIT-compiled, multithreaded DataFrame library that runs existing pandas code unchanged.

Most pandas performance advice boils down to "write it differently". At Conf42 Python 2025, [Sourav Saha](https://www.conf42.com/Python_2025_Sourav_Saha_firedricks_dataframe_jit), Senior Research Engineer at NEC Corporation, made the case for letting a compiler do the rewriting instead. His team's library, FireDucks, keeps the pandas API, executes lazily, optimises the query plan just in time and runs the result on multithreaded C kernels.

It is a talk from the people who build the library, so expect a pitch, but a technical one: the first half is a genuinely useful lesson in pandas performance whether or not you ever install FireDucks.

## Three quizzes about your pandas habits

Saha opens with code quizzes. First, chained expressions versus a sequence of named intermediates. With the step-by-step version, every intermediate DataFrame stays referenced until the function ends, so Python cannot garbage-collect it. Chain the calls and each intermediate can be freed as soon as the next step has consumed it.

Second, sorting a whole frame when you only need two columns. Every other column gets sorted too and is thrown away. Select the columns first and the sort does a fraction of the work: projection pushdown.

Third, joining employees to countries and then filtering for one category, versus filtering first and joining a smaller table. That is predicate pushdown. Put the two together (narrow the columns, then the rows, then do the expensive work) and you have the execution order Saha wants every data scientist to internalise. It is the kind of thing SQL engines have done for decades while pandas politely did exactly what you typed.

## Lazy execution makes the compiler possible

FireDucks does not run your operations when you call them. It records instructions in an intermediate representation (the "FIRE" in the name stands for Flexible IR Engine; the ducks are a nod to the animal-themed DataFrame libraries, with no link to DuckDB). Execution is triggered when you print, write to CSV or Parquet, or aggregate. At that point the compiler inserts projections, reorders filters ahead of sorts, eliminates common subexpressions (his example: the same string-to-datetime conversion computed twice in a Kaggle notebook) and drops dead code, such as a sort whose result is never used.

There is pandas-specific tuning too. A groupby sorts by key by default, which is wasted work if you sort by the aggregated value afterwards; FireDucks spots that and sets `sort=False` for you. Saha measured the manual version on 100 million rows with high cardinality: 50 seconds with the default, 30 with the flag off.

## The numbers he showed

On TPC-H query 3 at scale factor 10, written naively in pandas, he reported 203 seconds and about 60 GB of memory. Hand-optimising the pandas code brought it to 13 seconds and 5.5 GB. FireDucks ran both the naive and the optimised versions in about 4.24 seconds and 3.3 GB. A Bitcoin moving-average demo went from about 4 seconds to 275 milliseconds, with only the import line changed. He also showed DB-benchmark and TPC-H scaling comparisons against Polars, DuckDB and Modin; treat those as the vendor's own benchmarks.

Usage is deliberately boring: `pip install`, swap `import pandas` for `import fireducks.pandas`, or run `python -m fireducks.pandas script.py` to patch every import. At the time of the talk it supported Linux only (WSL works) and Python 3.9 to 3.12.

## Who should watch

Anyone with a slow pandas notebook and no appetite to port it to Polars. Even if you stay on plain pandas, the chaining and pushdown section will make your code faster tomorrow.

## Related Conf42 talks

- [Idiomatic Pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) by Matt Harrison at Conf42 Python 2021, the chaining argument from the other direction.
- [Polars: A highly optimized dataframe library](https://www.conf42.com/Machine_Learning_2023_Matt_Harrison_polars_optimized_dataframe_library) by Matt Harrison at Conf42 Machine Learning 2023.
- [Streaming DataFrames: A New Way to Process Streaming Data in Python](https://www.conf42.com/Python_2024_Tomas_Neubauer_dataframes_process_streaming_data) by Tomas Neubauer at Conf42 Python 2024.

[Watch Sourav Saha's talk](https://www.conf42.com/Python_2025_Sourav_Saha_firedricks_dataframe_jit) or the [YouTube recording](https://youtu.be/FPUby5Ecqj0).

## Watch the talk

[Introducing FireDucks: A Multithreaded DataFrame Library with JIT Compilation](https://www.conf42.com/Python_2025_Sourav_Saha_firedricks_dataframe_jit) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
