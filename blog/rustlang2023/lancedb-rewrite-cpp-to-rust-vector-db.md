# LanceDB rewrote its C++ core in Rust in under a month and got faster

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/rustlang2023/lancedb-rewrite-cpp-to-rust-vector-db

In short: Lei Xu (LanceDB) at Conf42 Rustlang 2023 on rewriting LanceDB from C++ to Rust, hand-tuned SIMD k-means and a vector index built for S3

Most rewrite stories end with a small performance apology. This one ends with a speed-up. At Conf42 Rustlang 2023, [Lei Xu](https://www.conf42.com/Rustlang_2023_Lei_Xu_lancedb_oss_serverless_vector_db), creator and CTO of LanceDB, explains how his team threw away a C++ implementation of the Lance columnar format, rebuilt it plus vector search in Rust in less than a month with two engineers, and ended up with better performance than the original.

"We were surprised that the performance was actually better than our original C implementations," Lei Xu said at Conf42 Rustlang 2023. The team had no Rust experience before the rewrite started in January 2023.

## What LanceDB is

He describes it as SQLite or DuckDB, but for vectors: an open source, in-process vector database, with no server and no Kubernetes to run. It does vector search, SQL and full text search, and stores multimodal data (images, text, video) alongside its embeddings. The vector index was cloud native from day one, so data and index can live directly on S3 and still answer quickly. It sits on Lance, a columnar format compatible with Apache Arrow, which he says matches Parquet on scans and delivers 2,000 times faster point queries.

## Why they left C++

CMake came first. Lei Xu is blunt that fighting the C++ build system while trying to ship to customers was the main reason to try Rust. Cargo, by contrast, made high-quality libraries easy to pull in. He also credits the compiler's error messages and Rust's opinionated habits around modules, tests and benchmarks for saving the team arguments about code standards. Two more reasons were specific to a database: Rust embeds cleanly into other languages for multi-language SDKs, and `std::arch` gives direct access to SIMD instructions in the standard library.

## Building a vector index that lives on S3

A vector database finds the nearest neighbours in a space of hundreds to thousands of dimensions. A typical LanceDB dataset, per his slides, has 768 to 1,536 dimensions and 500,000 to a billion float32 vectors. The curse of dimensionality means you can't be both perfectly accurate and fast, hence approximate nearest neighbour indexes. Putting everything on S3, with its random I/O latency, adds a second problem on top.

LanceDB's first index is IVF_PQ. K-means splits the space into Voronoi cells, product quantization compresses the vectors inside each cell, and a query scans only the few partitions closest to it. The on-disk layout keeps the IVF centroids at the start of the file, opens it once and caches them, then scans the chosen partitions and does a merge sort for the final result. Metadata filters are applied at the end for hybrid search.

## Yet another k-means, on purpose

The team wrote its own k-means on top of arrow-rs and tuned it by hand: SIMD distance functions for x86_64 and aarch64, L1/L2 cache-friendly layouts and manual loop unrolling. He reports it beat NumPy, Arrow and LLVM auto-vectorization in their benchmarks, all on stable Rust.

The tooling he praises is concrete: `#[cfg(...)]` for multi-architecture code (a relief after C's defines), `#[inline]`, `cargo bench` as part of the development culture, `cargo flamegraph`, and the Compiler Explorer at godbolt to check the generated assembly uses the right instructions. His one wish was generic specialization, which C++ has and stable Rust doesn't.

## The rest of the stack

SQL comes from sqlparser-rs and DataFusion, full text search from tantivy with customisations, and async I/O from tokio, futures and object_store. The Python and TypeScript SDKs use PyO3 and Neon, and there's a Rust crate too. His closing argument: only C, C++ and Rust can realistically build a multi-language in-process database, and the choice was obvious. He ends by announcing LanceDB Cloud, a managed service you reach by changing the connection URL.

## Who should watch

Database and search engineers, anyone weighing a C++ to Rust rewrite, and people who want a quick primer on how IVF_PQ indexes work. It's a mix of architecture and performance tuning, with no live demo.

## Related Conf42 talks

- Zain Hasan on [vector databases](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) at Conf42 Machine Learning 2023.
- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work) at Conf42 Machine Learning 2024.
- Felipe Zapata on [Rust for numerical applications](https://www.conf42.com/Rustlang_2023_Felipe_Zapata_numerical_applications), also at Conf42 Rustlang 2023.

[Watch Lei Xu's talk](https://www.conf42.com/Rustlang_2023_Lei_Xu_lancedb_oss_serverless_vector_db)

[Watch the talk on YouTube](https://youtu.be/eOe3sxE_AkI).

## Watch the talk

[LanceDB: A OSS serverless Vector Database in Rust](https://www.conf42.com/Rustlang_2023_Lei_Xu_lancedb_oss_serverless_vector_db) at Conf42 Rustlang 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
