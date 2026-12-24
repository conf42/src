# Four Spark jobs that adaptive query execution still won't save

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/spark-3-still-needs-manual-tuning

In short: Marcin Szymaniuk (TantusData) at Conf42 Machine Learning 2024 on debugging skew, exploding self-joins and lazy evaluation traps in Spark 3

Spark 3's adaptive query execution fixes a lot, but a perfectly correct SQL query can still run for an hour and never finish. Marcin Szymaniuk, CEO of TantusData, used his [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql) talk to walk through four simplified production cases where you still have to tune by hand, reading each one from the Spark UI the way you would on a real incident.

The schemas and SQL are deliberately tiny; the debugging method is the real thing.

## Why bother tuning Spark 3 at all?

His short history: Spark 1 was unstable and you kept asking ops to restart services. Spark 2 was stable, but correct SQL could still fail because of data distribution or size, and without knowing why you were left guessing at parameters. Spark 3 with AQE resolves many common problems, skewed left joins included, but not all of them. Knowing how to debug saves your time, your team's time and your cloud bill.

## How do you spot skew in the Spark UI?

Case one is a window function: for each user's app events, use lead() over a partition by user ID, ordered by timestamp, to get the next event's timestamp and see where users get stuck. Simple and correct.

The UI tells a different story. After 23 minutes, 126 tasks have finished and one is still running, on its fourth attempt. The stage shows only 5 GB of output but 150 GB of memory spill and 80 GB of disk spill. The event timeline is a wall of tiny green tasks finishing in about 10 seconds and one long bar that keeps failing.

The SQL tab is where he looks next, and the box to watch is Exchange. "Shuffle is something expensive in general, because it involves disk, network and so on," Marcin Szymaniuk said at Conf42 Machine Learning 2024. Hovering it shows hash partitioning by user ID, which maps the box back to your code. The input is 100 GB and a billion records, and the shuffle write side looks harmless with a top partition of 45 MB. The shuffle read side is where it breaks: one partition holds gigabytes, because one user produces far too many events and a single partition is always processed by a single task.

## How do you fix it?

First, confirm skew is the cause, and check whether it's a data bug or whether you can filter the problem users out. Upgrade to Spark 3 if you haven't, since many skew cases are handled for you there. If you still need a manual fix, change the grain: partition by user and day, not just user, then patch up the last event of each day, which now has no next timestamp, and union the pieces back. The result is an even task distribution, and a job that never finished now completes in about a minute.

He adds a caveat worth framing: decide what you are optimising for (wall clock time, cloud spend, your own time, or code simplicity) before you go further.

## What about a job that reads almost nothing and never ends?

Case two looks the same in the timeline, but the shuffle read is only 20 MB. The SQL tab gives it away: a sort-merge join already emitting more than 4 billion rows and climbing. It's a self-join of a products table on order ID for basket analysis, a Cartesian product per order, all handled by one task because the join key is the order ID.

The fix is salting: add a random salt to one side, duplicate the other across every salt value, and join on order ID plus salt. The row count doesn't shrink, but the work spreads across many tasks. In his run the top task drops to eleven minutes, with a salt range of around 180.

## Why does my loop get slower every iteration?

Cases three and four are lazy evaluation, taught on day one of every Spark course and forgotten by day two. Run a complex transformation in a loop and Spark just keeps appending to the plan: the first iteration takes 23 seconds, later ones a minute, then nine. He calls loops suspicious, "somewhat like doing a batch within a batch system". Checkpoint or materialise intermediate results, which also nudges you into splitting a huge DAG into maintainable modules.

The nasty one is non-determinism. Split a DataFrame into train and test by a random column, write both, and the random values are regenerated for each write, so the sets overlap and records go missing. A friend of his lost a lot of time to exactly that overfitting bug. Use the standard library split, or materialise first.

## Who should watch

Data engineers who own Spark jobs, and data scientists who run them and want to know when they're blocked. His closing advice applies to the second group: "You don't want to be a PhD in spark," but you should know when to ask for help, and who to ask.

## Related Conf42 talks

- Anant Kumar on [resilient Apache Spark clusters on Kubernetes](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters) at Conf42 Cloud Native 2025.
- Tun Shwe on [sketching algorithms for big data](https://www.conf42.com/Python_2024_Tun_Shwe_sketching_algorithms_big_data) at Conf42 Python 2024.
- Sruthi Erra Hareram on [Databricks analytics reliability](https://www.conf42.com/Incident_Management_2025_Sruthi_Erra_Hareram_databricks_analytics_reliability) at Conf42 Incident Management 2025.

[Watch the talk on YouTube](https://youtu.be/z77vlwwk6dc).

## Watch the talk

[Optimising Apache Spark and SQL for improved performance](https://www.conf42.com/Machine_Learning_2024_Marcin_Szymaniuk_apache_spark_sql) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
