# Your benchmarks belong in CI, next to your unit tests

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/python2023/benchmarks-in-ci-before-production-fire

In short: Everett Pompeii (Bencher) at Conf42 Python 2023 on catching performance regressions in CI with pytest-benchmark and continuous benchmarking, not in production

You run unit tests in CI so a feature regression never reaches users. Everett Pompeii, founder and maintainer of the open-source tool Bencher, used his Conf42 Python 2023 talk to argue that benchmarks deserve the same treatment, and showed how to go from pytest-benchmark on a laptop to continuous benchmarking that raises an alert before a slow commit ships.

It's a compact, code-first talk, and yes, it is built around FizzBuzz.

## How does a performance regression hide for three weeks?

Pompeii frames everything around one line: "Detection is a prerequisite to prevention." You can catch a slowdown in development, in CI or in production, and it usually ends up being production, where users already feel it whether or not your observability tool noticed first.

To make the point he tells a story (flagged in the slides as a work of fiction, any resemblance to your last incident entirely coincidental). A Flask calendar API gets a fun notification feature: v1 returns Fizz when the day of the month is divisible by 3. Users love it, so v2 adds Buzz for 5 and FizzBuzz for both. Then v3, FizzBuzzFibonacci: on days divisible by 7, return the nth Fibonacci number. It ships, users love it, and three weeks later production is on fire. After a day of digging through three weeks of commits, the culprit turns out to be the textbook recursive `fibonacci(n)` that calls itself twice per step.

## Micro benchmarks with pytest-benchmark

The fix starts locally. He picks pytest-benchmark because it plugs straight into pytest (airspeed velocity, asv, gets a mention as the other well-known option). You install it with pip, write a test that takes a `benchmark` fixture, and hand it the function to time; his test loops over every 7th day of the month calling `fibonacci`. Run `pytest fun_notification.py` as usual. The naive version took over a tenth of a second for that loop, which is not what you want on a hot endpoint.

Two flags make it useful over time. `--benchmark-autosave` writes results to a directory you can commit to git, and `--benchmark-compare=0001` puts a new run side by side with a saved one. Swap in a memoised Fibonacci, keep the benchmark untouched, rerun, and the comparison shows the drop directly.

He separates micro benchmarks (unit-level, one function) from macro benchmarks (integration-level, say the whole Flask endpoint that reads the date, calls the function and returns JSON). Macro benchmarks catch regressions in the libraries you depend on too, at the cost of more noise and larger numbers. Same mechanics, same trade-off as unit versus integration tests.

## Why local benchmarks aren't enough

Fixing the Fibonacci function made him a firefighter for a fire he lit. His review slide sums up the gap: production is too late, and development is local only. Saved results on one laptop are tied to that machine and hard to share across a team, so nobody else sees the trend.

## Continuous benchmarking with Bencher

The answer is to run the benchmarks in CI and track them. Rewinding the story, he adds a benchmark at v1 that calls `fun_notification` for every day 1 to 31. In CI, install the Bencher CLI (a Debian package from the GitHub releases) and wrap the pytest call in `bencher run`, with pytest-benchmark writing `--benchmark-json results.json` and Bencher reading the file in and storing the results.

At v2 nothing needs doing; CI just keeps recording. At v3 the naive Fibonacci lands way outside the distribution of earlier runs. You set a threshold, and a result beyond it triggers an alert, in CI, before customers see it. He keeps the statistics light: reruns vary a little, the averages of v1 and v2 sit close together, v3 is out in the tail.

He's upfront that asv also has basic continuous benchmarking if you want something simpler, and that Bencher is his own project.

## Who should watch

Python developers who've lost an afternoon hunting for whatever got slow, and teams that already gate merges on tests but treat performance as something to check in a dashboard after the fact. If you've never written a benchmark in Python, this doubles as a quick pytest-benchmark tutorial.

## Related Conf42 talks

- Yonatan Goldschmidt on [low-overhead application profiling using eBPF](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf) at Conf42 Python 2022.
- Hari Krishnan on [shift-left performance testing](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing) at Conf42 SRE 2021.
- Ranjan Mohan on [Python performance best practices](https://www.conf42.com/Python_2021_Ranjan_Mohan_performance_best_practices_pep) at Conf42 Python 2021.

[Watch Everett Pompeii's talk](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions)

[Watch the talk on YouTube](https://youtu.be/smbrrBTAMVg).

## Watch the talk

[Run Fast! Catch Performance Regressions in Python](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
