# Threads, asyncio or processes? A short Python concurrency primer

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/python-concurrency-threads-asyncio-or-processes

In short: Iyanuoluwa Ajao of Fyyne at Conf42 Python 2025 explains when to use threading, asyncio or multiprocessing, with a two-YouTube-videos analogy.

Python gives you three standard-library ways to do more than one thing at once, and picking the wrong one is how a *faster* script ends up slower. At Conf42 Python 2025, Iyanuoluwa Ajao, Senior Software Engineer at Fyyne, gives a compact primer on threading, asyncio and multiprocessing, and a decision rule for choosing between them.

This is an intro talk, and a short one. If you already reach for `asyncio.gather` without thinking, you can skip it. If you are the person on the team who keeps getting asked *why didn't threads make this faster?*, it is a tidy fifteen minutes to send around.

## Two YouTube videos explain the whole thing

Ajao's analogy carries the talk. Open two YouTube videos. If you play one while the other is paused and buffering, then swap, you are doing concurrency: tasks overlap in time, but only one runs at any moment, and the switching happens because something is waiting on the network. If both videos play at the same time, that is parallelism, and it only works because you have more than one CPU.

That framing lines up with the rule the talk ends on. I/O-bound work (network calls, the buffering video) wants concurrency. CPU-bound work (maths, number crunching) wants parallelism across cores.

## Synchronous first, then threads

He starts from the plain synchronous version: a loop using the `requests` library that finishes one download before starting the next, like watching video one to the end before even opening video two.

The threaded version swaps that loop for a `ThreadPoolExecutor`, which creates a pool of threads and an executor to manage them. In the analogy each video is a thread and you are the executor. The catch he points out: the operating system decides when a thread pauses and another runs, so any data the threads share has to be protected to stay thread-safe. Threads also cost memory, which matters once you have a lot of them.

## asyncio is faster, if your libraries cooperate

The asyncio version uses `async` and `await`, and that is the whole trade-off. Ajao's claim is that asyncio is faster and lighter on resources than threading, but it needs libraries that speak `async`/`await`. `requests` doesn't, so the asyncio example switches to `aiohttp`. Use a blocking library inside a coroutine and the benefit disappears.

His decision rule for I/O-bound work is refreshingly short:

1. Is there an async library for the thing you need to call? Use asyncio.
2. No async library? Use threading. He mentions boto3, AWS's Python SDK, as the kind of case where you may end up there.

## multiprocessing is for when the CPU is the bottleneck

For CPU-bound tasks the talk moves to `multiprocessing` and a process pool. By default the pool size matches the number of CPUs on the machine, which is exactly the *both videos play at once* case. Separate processes sidestep the problem threads have with CPU-heavy Python code, at the cost of heavier workers.

The summary slide is the one to screenshot: I/O-bound means asyncio or threading, CPU-bound means multiprocessing.

## Who should watch

Python developers early in their concurrency journey, and anyone onboarding juniors onto a codebase full of `async def`. It won't cover the GIL internals, free-threaded builds or structured concurrency with task groups; treat it as the map, then go read the docs for the terrain.

## Related Conf42 talks

- [Jayaganesh Kalyanasundaram's Concurrency for beginners](https://www.conf42.com/Golang_2021_Jayaganesh_Kalyanasundaram_concurrency_for_beginners) (Conf42 Golang 2021), the same question from the goroutine side
- [Atila Fassina's Multi-Thread demystified](https://www.conf42.com/JavaScript_2021_Atila_Fassina_MultiThread_demystified) (Conf42 JavaScript 2021), on getting work off the browser's main thread
- [Dmitry Vinnik on CompletableFuture and concurrency in Java](https://www.conf42.com/Enterprise_Software_2021_Dmitry_Vinnik_concurrency) (Conf42 Enterprise Software 2021)

[Watch Iyanuoluwa Ajao's talk](https://www.conf42.com/Python_2025_Iyanuoluwa_Ajao_python_concurrency_patterns)

[Watch the talk on YouTube](https://youtu.be/e1GoeJPTSrE).

## Watch the talk

[Three Python Concurrency Patterns: Choosing the Right One](https://www.conf42.com/Python_2025_Iyanuoluwa_Ajao_python_concurrency_patterns) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
