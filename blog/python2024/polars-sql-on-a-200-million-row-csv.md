# Polars lets you run plain SQL on a CSV bigger than your RAM

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/polars-sql-on-a-200-million-row-csv

In short: Tom Levy (Own Company) at Conf42 Python 2024 on Polars SQLContext with lazy frames, streaming sinks and CTEs over a 200-million-row CSV.

If you think in SQL but your data lives in CSV files too big to load, Polars has a shortcut. At Conf42 Python 2024, Tom Levy, Software Engineer at Own Company, showed how Polars' SQL context runs ordinary SQL queries, common table expressions included, over lazy frames, using a 200-million-row Pokémon dataset that won't fit in memory on most laptops.

It's a short, hands-on talk: four sections, all code, built on one running example with a Pokémon theme that does more teaching than you'd expect.

## What is Polars, and why reach for it?

Tom Levy said at Conf42 Python 2024: "Polars is a data frame interface on top of an online analytical processing query engine." It is written in Rust with Apache Arrow as the memory model, which gives it memory management without a garbage collector.

His list of reasons: speed (he points to the published Polars benchmarks against pandas and others), memory efficiency, I/O against local and cloud storage, lazy evaluation, an API that is friendly to people coming from other dataframe libraries, the SQL context, the usual filter, sort, join, group and aggregate operations, interoperability with pandas, and an open-source licence the maintainers say will stay that way.

## SQL on a dataframe in five lines

The warm-up is a three-row dataframe of trainers with an id, a name and a badge count. You create an SQL context, register the dataframe under a table name, and run a query selecting the trainers with eight badges. Passing `eager=True` returns a ready dataframe instead of the default lazy frame, which is fine when the result is small. One trainer comes back.

## How do you query a file that doesn't fit in memory?

This is the core of the talk. The Pokémon file has 200 million rows and four columns: id, name, type and trainer. Instead of reading it, `scan_csv` returns a lazy frame that only references the file, so nothing is processed until a query runs.

Two schema strategies sit side by side. For the Pokémon file, `infer_schema_length` tells Polars how many rows to sample to guess column types (more rows, slower inference). For the trainers file he spells the schema out: integer id, string name, integer badges. `register_many` registers both tables at once, and a quick `SHOW TABLES` confirms the context sees them.

Then the actual question: the id and trainer of every Charizard. Why Charizard? "Because everyone loves charizard," he said. Since the query returns a lazy frame, he doesn't collect it at all: `sink_csv` evaluates the query in streaming mode and writes straight to a result file, so neither the input nor the output has to fit in memory.

## CTEs work too, so long queries stay readable

Common table expressions let you name a temporary result and build on it. His example defines `champions`, the trainers with eight badges (anyone who has finished a Pokémon game knows that's what it takes to beat the league), then joins it to the Pokémon table on trainer name with an alias, capped with `LIMIT 6`. This time he collects with streaming enabled, so results arrive in pieces rather than all at once, and converts the rows to dictionaries. The dataset has a single champion, so six rows come back.

His closing caveat matters: Polars' SQL does not support every SQL operation, and the user guide lists what is covered. The API on screen is from early 2024, and Polars moves fast, so check the current docs before copying it.

## Who should watch

Analysts and engineers fluent in SQL who keep hitting memory limits with pandas, and anyone curious what lazy evaluation buys you in practice. If you already know Polars inside out, this is a quick refresher on the SQL side rather than new ground.

## Related Conf42 talks

- Matt Harrison on [Polars, a highly optimised dataframe library](https://www.conf42.com/Machine_Learning_2023_Matt_Harrison_polars_optimized_dataframe_library).
- Matt Harrison again on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas).
- Sourav Saha on [FireDucks, a multithreaded dataframe library with JIT compilation](https://www.conf42.com/Python_2025_Sourav_Saha_firedricks_dataframe_jit).

[Watch Tom Levy's talk](https://www.conf42.com/Python_2024_Tom_Levy_data_refinement_sql_csv)

[Watch the talk on YouTube](https://youtu.be/eoXwZTQvZwE).

## Watch the talk

[Mastering Data Refinement: Unleashing the Power of SQL in Python using Polars](https://www.conf42.com/Python_2024_Tom_Levy_data_refinement_sql_csv) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
