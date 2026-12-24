# In Polars, method chaining is how the query planner gets to help

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/polars-chaining-lazy-query-planner

In short: Matt Harrison (MetaSnake) at Conf42 Machine Learning 2023 on Polars, with tight types, chained lazy queries, and why apply is the slow path

Matt Harrison, the Python and data science trainer behind MetaSnake and author of Effective Pandas, took a US government fuel economy dataset through Polars 0.17 at Conf42 Machine Learning 2023. The takeaway: write Polars as one long chain, because chaining is more readable and it hands the lazy query engine everything it needs to skip work.

He has opinions to back it. He has worked with data since 1999, built his own OLAP engine in Python in 2006, and has written several books on pandas. This talk is a live notebook, not slides.

## How much memory do the right types save?

The dataset has 41,000 rows and 83 columns. Harrison keeps a subset of columns, which weighs about 8 MB, then tightens the types step by step. Polars checks casts strictly, unlike pandas 1: converting combined mileage to `Int8` fails because values reach 131, so he moves to an unsigned 8-bit integer, which goes up to 255. Mileage, cylinders and displacement become `UInt8`, range, fuel cost and year become `UInt16`, and the frame drops to about 5.8 MB without losing data.

Strings get the same treatment. Drive, make and model become categoricals (4 MB). Then he uses the `str` expression namespace to pull the number of speeds out of the transmission column with a regex and a boolean for manual gearboxes, and selects only the columns he needs: about 2.5 MB. Nulls in drive and cylinders turn out to be mostly electric vehicles, so he fills them deliberately. A timestamp column with EDT and EST suffixes gets string replacements, `strptime` with UTC, then a conversion to New York time.

## Why chain at all?

Harrison wraps the parenthesised chain in a function and then shows the payoff. Swap `read_csv` for `scan_csv`, make it lazy, end with `collect`, and nothing runs until the end. Polars then reads only the columns the chain uses out of the 83, and can do predicate pushdown on top.

The usual objection is that chains are impossible to debug. He disagrees: a `pipe` step can print the shape at any point, and another can save the intermediate frame to a global for inspection. "So I don't think that chaining is necessarily hard to debug," Matt Harrison said at Conf42 Machine Learning 2023.

## Where does Polars get slow?

Function application. Converting miles per gallon to litres per 100 km with `apply` took 4 milliseconds; the same result as plain arithmetic (235 divided by the column) took 150 microseconds. Each `apply` pulls values out of the Arrow memory that Polars implements in Rust, turns them into Python objects, runs your function and writes them back. His advice: "You want to try and avoid crossing that, what I would call the rust to python boundary there."

## Aggregation, pivots and the pandas escape hatch

The last part covers `group_by` with `agg`, a `when`/`then`/`otherwise` expression that labels makes as US or other (it trips over the categorical type until he casts back to a string), and a `pivot` to get one column per country. Polars has no plotting, so he hands results to pandas with `to_pandas`, sets the year as the index, sorts it (Polars does not keep group order, because that would cost speed) and plots. The charts show combined mileage climbing around 2008 to 2010.

## Who should watch

pandas users weighing Polars, and anyone who learned Polars from the docs and never saw why lazy mode cares about chaining. It is a hands-on intro at the 0.17 API, so expect some method names to have moved since; the ideas have not.

## Related Conf42 talks

- Matt Harrison's earlier [Idiomatic Pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) at Conf42 Python 2021.
- Sourav Saha on [FireDucks, a JIT-compiled dataframe library](https://www.conf42.com/Python_2025_Sourav_Saha_firedricks_dataframe_jit).
- Tomas Neubauer on [dataframes for streaming data](https://www.conf42.com/Python_2024_Tomas_Neubauer_dataframes_process_streaming_data).

[Watch Matt Harrison's talk](https://www.conf42.com/Machine_Learning_2023_Matt_Harrison_polars_optimized_dataframe_library)

[Watch the talk on YouTube](https://youtu.be/BBQPeLYpdLY).

## Watch the talk

[Polars: A highly optimized dataframe library](https://www.conf42.com/Machine_Learning_2023_Matt_Harrison_polars_optimized_dataframe_library) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
