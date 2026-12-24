# Shrink the pandas DataFrame before you rent a bigger machine

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/pandas-memory-tricks-before-buying-ram

In short: Marco Carranza (Teamcore Tech) at Conf42 Python 2022 on pandas memory tricks, then Vaex, Modin and PySpark as data outgrows one machine

The script works on the sample file and crashes on the real one. At Conf42 Python 2022, Marco Carranza, technical co-founder of Teamcore Tech, laid out a ladder of fixes for data that has outgrown memory: six pandas tricks first, then vertical scaling in the cloud, then Vaex, Modin and finally PySpark. His recurring advice is to climb only as far as you need, and to optimise the DataFrame before throwing money at it.

He has used Python for more than 15 years, and Teamcore runs sales data from retail stores through machine learning models, so the examples come from people who actually hit these limits.

## How much memory can a few lines of pandas save?

More than you would guess, and he brings the numbers:

- **Sparse columns.** A column full of NaN values switched to a sparse dtype used 41% less memory.
- **Sampling.** `DataFrame.sample` gives a uniform sample whose descriptive statistics and histograms track the full data; taking the first thousand rows does not, and he shows the two diverge.
- **Load only the columns you need.** A 3.8 GB text file with 77 columns took 4.5 GB in memory; keeping four columns brought it to a little over 300 MB. You can do this at read time.
- **Smaller numeric types.** A column holding values from one to nine stored as int64 used 196 MB; as int8 it used 24 MB, an 87.5% cut from one line.
- **Categoricals.** A two-value text column went from 142 MB as object to 2.4 MB as category, a 98% reduction.
- **Chunked reads.** A file of almost 4 GB read with `chunksize` in blocks of 500,000 rows, aggregating each block and releasing it before the next.

## When is a bigger machine the right answer?

Sometimes. He is candid that the easiest fix for missing RAM is renting more, and cloud notebooks make it trivial: Binder, Kaggle Kernels, Google Colab, Azure Notebooks, with machines past 1 TB of RAM. No code changes, and you pay only for what you use.

"Of course, if you forget to turn off your machine, you'll have to pay that too," Marco Carranza said at Conf42 Python 2022.

The catch is that unoptimised code stays unoptimised. Long term it is expensive, it does not scale well and it is not production ready.

## Vaex, Modin or PySpark?

Each gets a pros-and-cons pass:

**Vaex** works with datasets larger than memory, where the limit is the size of your disk. It memory-maps the data and never copies it into RAM unless asked, computes lazily with virtual columns, and claims statistics at up to a billion rows per second. It prefers HDF5, and `vaex.from_csv(..., convert=True)` converts a big CSV in chunks on the fly. The syntax is close to pandas but not identical, and the project is younger.

**Modin** keeps the pandas API: change the import to `modin.pandas` and your code uses every core instead of one, with Dask or Ray to spread work across a cluster. The project quotes a 4x speed-up on an 8-core machine. The costs are cluster setup, the usual distributed-systems debugging, and memory needs as high as pandas'.

**PySpark** is the all-in option when data and computation both have to be distributed. It brings a mature ecosystem and Hadoop integration, but you rewrite your pandas code in a different syntax, small datasets run slower than in pandas, MLlib has fewer algorithms, and Spark is hungry for RAM.

## Who should watch

Analysts and data engineers whose notebooks have started to swap, and anyone about to propose a Spark cluster for a 4 GB CSV. The pandas section alone pays for the half hour. He signs off with Donald Knuth's line about premature optimisation, which is fair warning not to start at the top of the ladder.

## Related Conf42 talks

- Matt Harrison on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) at Conf42 Python 2021.
- Marcin Szymaniuk on [Apache Spark SQL](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql).
- Anant Kumar on [running Apache Spark clusters](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters).

[Watch Marco Carranza's talk](https://www.conf42.com/Python_2022_Marco_Carranza_strategies_data_growth)

[Watch the talk on YouTube](https://youtu.be/f4xMh2gWY-g).

## Watch the talk

[Strategies for working with data as it grows](https://www.conf42.com/Python_2022_Marco_Carranza_strategies_data_growth) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
