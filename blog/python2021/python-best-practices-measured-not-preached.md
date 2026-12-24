# Python best practices, timed with a stopwatch instead of argued in a PR

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/python-best-practices-measured-not-preached

In short: Ranjan Mohan (Thales) at Conf42 Python 2021 on Python habits that pay off, from fail-fast checks to lazy imports, lru_cache and join, each one benchmarked

Most Python style advice arrives as a code review comment with no evidence attached. At Conf42 Python 2021, Ranjan Mohan, Senior Software Engineer at Thales, took a handful of those comments (use built-ins, fail fast, import late, cache pure functions, join strings, reach for generators) and ran each one against a timer or a memory counter on screen. The takeaway: most of the folklore holds up, a couple of results are closer than you'd think, and readability still wins the tie-breaks.

He opens with an honest caveat that many benchmark talks skip: his execution times don't exclude CPU context-switch time, so the numbers are indicative. He leans on the gaps being large enough that the noise doesn't matter, and for most of the examples it clearly doesn't.

## Is failing fast actually faster?

His example converts years to months. The fail-late version checks the valid case first, computes, and raises in the else branch; the fail-fast version checks for the invalid input first and raises immediately. Run over a thousand invalid inputs (from -1000 up to -2), fail-fast came out at more than a 50% cut in average time.

The fine print is the useful bit. That result assumes the failure check and the validity check cost about the same. If your validity test is much cheaper than your failure test, the ordering flips. So the rule is really: put the cheap check that rejects the most traffic first.

## What does a top-of-file import cost?

The most practical number in the talk. A baseline function that does nothing rounds to zero milliseconds; a function that imports numpy and urllib took about 264 milliseconds on the first call. Now picture a call chain crossing several modules, each with heavy global imports it doesn't need for the path being run, and those hundreds of milliseconds stack into seconds.

His advice is to import expensive libraries inside the method, class or block that needs them. He admits the trade-off (you lose the tidy list at the top of the file) and argues IDEs and dependency tools make that list less important than it used to be. Anyone who has watched a CLI tool take two seconds to print its help text will nod along.

## When should you reach for lru_cache?

For a pure function, where the same input always gives the same output. His demo sums the first n Fibonacci numbers recursively, once plain and once wrapped in an LRU cache holding 128 entries. The uncached version's time rises exponentially with n; the cached one stays close to zero throughout.

The one caveat he gives: skip the cache when the input objects are expensive in memory, because the cache will happily hold on to them. For a function taking a single integer, Ranjan Mohan said at Conf42 Python 2021, "you could jolly well use a cache to improve performance by several manifolds."

## Loops, comprehensions or map?

The test squares a list of numbers, run for input sizes from zero to 1 million in steps of 10,000. List comprehension was the clear winner, the plain for loop sat in the middle, and map was slowest. Then he argues against his own chart a little: he still prefers map for cleaner code, says its advantage shows up at much larger inputs, and warns that comprehensions with several conditions or nested objects become a cognitive-load problem for the next reader. Use comprehensions freely for simple cases, in other words, and stop when they need a comment to explain them.

## Strings, dictionaries, generators and membership

"Any PR where I see string concatenation about 90% of the time, I see a comment that says use join, don't use plus," he said, and the benchmark backs up the reviewers: concatenating lists of 1 to 1,000 strings with plus is erratic and trends upward, while join stays close to zero.

The dictionary example is more nuanced. Counting fruit with an explicit membership check versus dict.get with a default gives mixed results per operation: get can lose on updates because of the extra indirection for the default. Averaged over adds and updates together, get comes out ahead, and it fits on one line.

Generators versus building a list shows the memory side: the list's size grows steadily with the number of values, while the generator object stays constant because it produces values only when iterated. And for checking whether a value is in a large list, the in keyword beats a hand-written for loop on both time and readability.

## Who should watch

Python developers in their first couple of years, and reviewers who want numbers to point at instead of an appeal to authority. It's a short, demo-driven talk; experienced Pythonistas will know the rules, but the import-cost and fail-fast caveats are worth the time. He also mentions sharing the repository with the code and a best-practices markdown file.

## Related Conf42 talks

- Yonatan Goldschmidt on [low-overhead application profiling using eBPF](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf) at Conf42 Python 2022, for when the stopwatch isn't enough.
- Everett Pompeii on [catching performance regressions](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions) at Conf42 Python 2023, which turns one-off benchmarks into CI checks.
- Ukanah Dean on [Python security best practices](https://www.conf42.com/Python_2024_Ukanah_Dean_python_security_best_practices_protecting_common_vulnerabilities) at Conf42 Python 2024.

[Watch Ranjan Mohan's talk](https://www.conf42.com/Python_2021_Ranjan_Mohan_performance_best_practices_pep)

[Watch the talk on YouTube](https://youtu.be/ioFwOt3_aWg).

## Watch the talk

[Python - best practices](https://www.conf42.com/Python_2021_Ranjan_Mohan_performance_best_practices_pep) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
