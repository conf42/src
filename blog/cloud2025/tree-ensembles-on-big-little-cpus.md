# Tree ensembles on big.LITTLE CPUs need a worker pool, not more threads

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/cloud2025/tree-ensembles-on-big-little-cpus

In short: Andrei Stroganov of Samsung Research at Conf42 Cloud Native 2025 shows why random forests stall on heterogeneous CPUs and how a worker pool gave a 4x speedup.

Adding threads made inference slower, and the CPU was the reason. At Conf42 Cloud Native 2025, Andrei Stroganov, lead software engineer at Samsung Research, showed how random forest and gradient boosting inference in ONNX Runtime hits a concurrency penalty on heterogeneous CPUs, and how a simple worker pool with small batches removed it and delivered a four to five times speedup.

It is short, focused and has charts. The kind of talk you watch once and then remember the next time `n_jobs` doesn't help.

## Heterogeneous CPUs break an old assumption

Heterogeneous CPUs, the big.LITTLE design from phones, mix high-performance cores with energy-efficient ones on one chip. Andrei notes they are making their way into servers, which is why this matters beyond mobile.

Tree ensembles run on CPUs because their branching structure doesn't suit GPUs or NPUs. A random forest trains many trees on random subsets of the data; a gradient boosting machine trains trees in sequence, each correcting the last. Libraries such as ONNX Runtime, XGBoost and LightGBM parallelise them by giving each thread a share of trees or a share of the dataset. Both strategies quietly assume all cores are equal.

## The experiment

The setup is concrete: a weather forecasting dataset with 21 numerical features, an octa-core CPU with one very fast core, three slower cores and four efficiency cores, models of up to 100 trees, all run in ONNX Runtime.

With stock multithreading, random forest gets faster up to six threads and then slower with seven and eight. Gradient boosting is worse: the best case was two threads, more threads carried a large penalty, and the gain over one thread was only 1.2 times. You can't tell in advance which thread count is right.

## Why equal slices waste fast cores

Andrei's diagram explains it. Give equal work to a fast core, a core half its speed and two slow cores, and the fast core finishes early and idles while everyone waits for the slowest. Even with work stealing, where finished cores take over unfinished parts, cores still sit idle.

## The fix: tiny batches and a queue

The worker pool pattern splits the dataset into many small batches. Each worker thread takes a batch, processes it and asks for the next. Fast cores simply take more batches. Andrei's batch size was around 400 to 800 samples: small enough for the slowest core to finish in reasonable time, large enough that queue handling doesn't eat the gains.

With the pool, both models scale cleanly with thread count. Random forest plateaus at six to eight threads when the hardware runs out, with no penalty, and gradient boosting is fastest at eight threads, about four times faster. His summary across both models is a four to five times boost, from a change in scheduling rather than in the model, delivered through a custom C++ wrapper.

## Who should watch

ML engineers serving tree models on CPU, anyone deploying to ARM servers with mixed cores, and engineers who like a clean before-and-after benchmark. The lesson generalises: when cores are unequal, schedule by pulling work, not by splitting it.

## Related Conf42 talks

- Ron Lyle Dagdag's [Leverage Power of Machine Learning with ONNX](https://www.conf42.com/Machine_Learning_2021_Ron_Lyle_Dagdag_Leverage_Power_ONNX) introduces the runtime used here.
- Chinmay Naik's [Go Concurrency powering a Gigabyte scale real-world data pipeline](https://www.conf42.com/Golang_2024_Chinmay_Naik_concurrency_gigabyte_realworld) shows worker patterns in Go.
- Iyanuoluwa Ajao's [Three Python Concurrency Patterns: Choosing the Right One](https://www.conf42.com/Python_2025_Iyanuoluwa_Ajao_python_concurrency_patterns) compares the Python options.

[Watch Andrei Stroganov's talk](https://www.conf42.com/Cloud_Native_2025_Andrei_Stroganov_ml_ensemble_performance)

[Watch the talk on YouTube](https://youtu.be/_oY0IcgLDTI).

## Watch the talk

[Tree Ensemble Classifiers on heterogeneous platforms: Performance & Scalability Challenges](https://www.conf42.com/Cloud_Native_2025_Andrei_Stroganov_ml_ensemble_performance) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
