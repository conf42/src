# Swapping containers for WebAssembly when every sensor needs its own model

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/wasm-instead-of-containers-forecasting

In short: Piotr Stepinski (infinitii ai) at Conf42 Machine Learning 2024 on running Rust and Polars forecasting models as WASM in Deno instead of containers

When every sensor site needs its own refitted model, the container start-up cost starts to dominate the actual maths. Piotr Stepinski, CTO of infinitii ai, used his [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) talk to test whether WebAssembly can replace containers as the runner for time series forecasting jobs, using a Rust model built on Polars and executed by Deno. His verdict is a qualified yes: promising, not production-ready.

It is a short, honest experiment report, including the parts that went badly.

## Why do containers stop scaling here?

His story starts with water engineering in York, Canada: sensors in pipes measuring level, velocity and temperature, with the usual data quality mess of dead batteries, malfunctions and spikes. Even if the ideal outlier model were a simple linear fit, time series data brings autocorrelation and seasonality, and every location needs its own slope. So instead of one model deployed once, you get one model per site, refitted over and over.

His team's current pipeline is a sensible one: Kubernetes, Cassandra for time series storage, Kafka feeding jobs to worker services. It is fine at hundreds of sites. At hundreds of thousands, the per-job process overhead of spinning up a container environment becomes the latency problem. WebAssembly modules are smaller and faster to start than containers, and WASI lets them run outside the browser, which makes them an interesting candidate for exactly this kind of fan-out.

## What model did he use?

Deliberately a simple one: a daily pattern. Average the signal into five-minute buckets across the day and you get a profile of a typical day. His team uses it as a baseline, and he says it is surprisingly hard to beat when predicting the signal. He implemented it in Rust with Polars, which he pitches as a faster pandas thanks to the Arrow data model and lazy evaluation.

## What went wrong on the way?

Plenty, and this is the most useful part of the talk. Getting Python into WASM failed. The lack of sockets in WASM makes something as basic as an HTTP request a project. Embedding Wasmtime in Rust meant manual memory allocation and, in his words, dependency hell.

"At some point I even thought that what I'm gonna show during this talk, so I'm gonna show lessons learned, my failure," Piotr Stepinski said at Conf42 Machine Learning 2024.

The rescue was Deno, which runs WASM binaries natively. He compiled the Rust daily pattern with wasm-pack, wrote a small JavaScript runner that executes it over randomly chosen CSV files, and compared it against the same daily pattern written in NumPy and called from JavaScript. In the demo the Rust/WASM version gets through almost 150 MB of files in about a second, and the Python version is slower to start and slower to finish.

## So can you use it in production?

Not yet, by his own account. Three gaps remain:

- **Python.** You can't really compile Python data science code to WASM, and most of the field writes Python.
- **Sockets.** Still missing, which blocks normal I/O.
- **Parallel processing.** Deno handled it for his experiment, but in general you have to solve it yourself, in Rust or otherwise.

He doesn't see WASM and Docker as rivals, either, pointing at early WASM-based workloads on Kubernetes. He hopes to come back with a part two on actually running it in production.

## Who should watch

MLOps engineers running many small models where orchestration costs more than inference, and Rust-curious data scientists. If you want a production recipe, this isn't it; if you want to know which walls you'll hit before you start, it is time well spent.

## Related Conf42 talks

- Matt Harrison on [Polars, the optimised DataFrame library](https://www.conf42.com/Machine_Learning_2023_Matt_Harrison_polars_optimized_dataframe_library) at Conf42 Machine Learning 2023.
- Akmal Chaudhri on [WebAssembly for in-database ML](https://www.conf42.com/Machine_Learning_2023_Akmal_Chaudhri_webassembly_indatabase_ml) at Conf42 Machine Learning 2023.
- Deepu K Sasidharan on [containerless Kubernetes with WebAssembly](https://www.conf42.com/Rustlang_2024_Deepu_K_Sasidharan_kubernetes_containerless_webassembly) at Conf42 Rustlang 2024.

[Watch the talk on YouTube](https://youtu.be/N9RL8t4qmVE).

## Watch the talk

[Forecasting time-series with Polars and Deno](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
