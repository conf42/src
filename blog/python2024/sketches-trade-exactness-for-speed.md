# Sketching algorithms trade a little accuracy for a lot of speed

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/python2024/sketches-trade-exactness-for-speed

In short: Tun Shwe (Quix) at Conf42 Python 2024 on data sketches, the kilobyte-sized structures that answer big-data queries in one pass with known error bounds.

Your slow `GROUP BY` on a billion high-cardinality rows has a cheaper cousin: answer approximately, with an error bound you can prove. At Conf42 Python 2024, Tun Shwe, VP of Data and DevRel at Quix, gave a tour of sketching algorithms, the small, single-pass data structures that turn big-data questions into small-data ones, and showed how to use them from Python with Apache DataSketches.

## What counts as a sketch?

His working definition: sketches are small, stateful, streaming programs that deal with huge volumes of data and return approximate answers orders of magnitude faster than exact techniques. Four properties carry the idea:

- **Small**: usually a few kilobytes, growing sublinearly as the input grows.
- **Streaming**: each item is seen exactly once.
- **Stateful**: a compact summary of what has been observed, never the raw items.
- **Fast and mergeable**: results combine without losing accuracy.

Tun Shwe said at Conf42 Python 2024: "It's grounded in the truth that when it comes to big data, approximate solutions are favorable over exact solutions, because they're a good tradeoff for memory resources and time."

He contrasts that with ChatGPT, which also hands you a best guess but won't tell you how wrong it might be. A sketch's estimator comes with mathematically provable error bounds, so you know how much to trust the answer.

## Why is the exact answer so slow?

He walks through the MapReduce word count from the Hadoop docs. After splitting and mapping, each node holds local counts that can't simply be added, because the same word shows up on several nodes. So the data gets shuffled until identical keys sit together, and only then reduced. Hadoop, Spark, Snowflake and most distributed databases work this way, and Jeff Dean's latency numbers make the cost plain: a datacenter round trip is thousands of times slower than a memory reference. "And the take home message here is that shuffling is slow," he said.

## Mergeability is the superpower

The retail example makes it concrete. Quix, in his hypothetical, opens four stores in the world's fashion capitals, London, Paris and Tokyo among them. Annual sales are additive, so you sum them. Unique products per store are not, because the London and Paris shelves overlap, and the identities are gone once you've aggregated. Store a sketch per store per day instead, union the days into a monthly sketch per store, then merge the European stores' sketches for a regional distinct count, in near real time and without a batch job that hauls raw data across stores.

## A tour of the sketch zoo

He groups the families he likes best:

- **Counting uniques and duplicates**: HyperLogLog and Compressed Probabilistic Counting for cardinality.
- **Frequent items**: heavy hitters or top-k, such as the most viewed talks at a conference.
- **Quantiles**: the 25th, 95th or 99th percentile of time spent on a page, with well-defined error bounds.
- **Sampling**: reservoir sampling keeps k samples from n items.

## How Count-Min works, with burgers

The worked example counts food orders. The naive version is a hash map from item to count, which grows with every new item and stops scaling as cardinality explodes. Truncating keys to three letters saves space until a burrito collides with a burger.

Count-Min runs each item through several hash functions instead, each pointing to a column in a small 2D array of counters. A burger hashes to positions 1 and 6, and both counters go up by one. To query, look up the item's positions and take the minimum, hence the name. With ten items it mostly matches the exact counts, but the taco shows the failure mode: one of its counters reached 4 from collisions while the true answer was 1. The fix is to make the array wider or add hash functions, the two knobs every sketch exposes.

## Getting started in Python

Apache DataSketches, which he says became an Apache top-level project in 2021, ships Java, C++ and Python implementations that are cross-language compatible, so a Java stream processor can feed a Python query side. His Jupyter demo loads Spotify artist data with pandas, asks for 90% confidence and 1% relative error, lets the library suggest the number of hashes and buckets, then estimates counts for popular artists. In production you'd feed it from Kafka, or from a change-data-capture stream with Debezium. And you may already have sketches: Druid, Postgres and Hive have supported them for years, with Apache Pinot and Spark adding them recently.

## Who should watch

Data engineers staring at expensive distinct counts and percentile dashboards, and anyone who has heard of HyperLogLog but never seen inside one. It's an approachable introduction: no proofs, plenty of pictures, one clean worked example.

## Related Conf42 talks

- Tomas Neubauer, his Quix colleague, on [streaming DataFrames in Python](https://www.conf42.com/Python_2024_Tomas_Neubauer_dataframes_process_streaming_data).
- Salman Saeed Khan on [probabilistic programming in Python](https://www.conf42.com/Python_2024_Salman_Saeed_Khan_probabilistic_programming).
- Marcin Szymaniuk on [optimising Apache Spark and SQL](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql).

[Watch Tun Shwe's talk](https://www.conf42.com/Python_2024_Tun_Shwe_sketching_algorithms_big_data)

[Watch the talk on YouTube](https://youtu.be/d8d9orr7WQQ).

## Watch the talk

[Sketching Algorithms: Making Sense of Big Data in a Single Stroke](https://www.conf42.com/Python_2024_Tun_Shwe_sketching_algorithms_big_data) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
