# Stop writing tests by hand and let Hypothesis pick the inputs

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/hypothesis-ghostwriter-stop-writing-tests

In short: Zac Hatfield-Dodds (Australian National University) at Conf42 Python 2021 on property-based testing, the Hypothesis ghostwriter and adaptive fuzzing

Most automated test suites automate one thing: re-running examples a human picked. At Conf42 Python 2021, [Zac Hatfield-Dodds](https://www.conf42.com/Python_2021_Zac_HatfieldDodds_stop_writing_tests_fuzzing_propertybased_testing), a researcher at the Australian National University and a maintainer of Hypothesis, argued for automating the rest: let the computer choose the inputs (property-based testing), write the test code (the Hypothesis ghostwriter) and decide what to run (adaptive fuzzing with HypoFuzz).

The title is provocative on purpose. He wants you to keep testing, just not by typing out input-output pairs.

## What's left to automate in a test suite?

Testing, in his definition, is running code to see what it does: choose inputs, run, check the result, repeat. Tools like pytest automate the repeat. Choosing inputs, deciding what to run and writing assertions for a particular output are still manual.

He shows this by growing a test for sorting. Hard-coded examples become a parametrised test, which scales but still needs every expected output worked out by hand. Without the answers, you can compare to a trusted implementation (the pre-refactor version, a single-threaded one, a slow bubble sort). Without that, check that the output is in order. But the empty list is always in order, so check the length. Then that the set of elements matches, which lets an evil sort turn 1, 2, 1 into 1, 2, 2. Finally, compare collections.Counter of input and output. Two properties, ordered output and the same elements, are the full definition of sorting, and he has just invented property-based testing.

## Let the random number generator be the pessimist

The remaining flaw is that you still pick the inputs, so you'll never test anything you didn't think of when writing the code. Hypothesis takes a description of the data instead: lists of mixed integers and floats, or lists of strings. Run the sort test with it and it fails at once, because NaN compares unequal to itself. His starter plan has three steps: pip install hypothesis, skim the docs, find lots of bugs.

## A ghostwriter for the test you were going to skip

The Hypothesis ghostwriter writes tests from a function signature. Pointed at sorted, it immediately covers the key and reverse arguments his hand-written demo forgot. It can also generate tests for idempotence (sorting twice changes nothing), equivalence between two implementations, commutative and associative properties, and the one he recommends to everyone: round trips, such as save then load or compress then decompress. "So for pretty much everyone I would recommend writing these round trip tests," Zac Hatfield-Dodds said at Conf42 Python 2021, because IO and persistence cross many abstraction layers and break more often than you'd expect.

The JSON round-trip demo is the best part. Hypothesis reports two distinct failures: NaN isn't equal to itself, and infinity with allow_nan off is invalid under strict JSON. Patch those with an assume and it finds a third: a list containing NaN does compare equal to itself, because CPython's list equality checks identity first as a performance shortcut. The real fix is to stop generating NaN at all.

## Migrating an existing test, one refactor at a time

You don't have to throw out your suite. His example is git-like business logic: create an empty repo, check out a new branch, assert it's active. Make the branch name a parameter, then a Hypothesis strategy that returns the same name, so nothing changes yet but the intent is clearer. Then widen the strategy. Git's real branch-name rules are long, so he settles for ASCII letters of reasonable length, and finally any repository, not just an empty one.

## Fuzzing all night

The last step hands the choice of what to run to the machine. Google's Atheris wraps libFuzzer and runs one function for hours or days, which suits C extensions and sanitisers, and it works with Hypothesis-generated inputs. HypoFuzz, his own pure-Python tool at hypofuzz.com, runs a whole test suite at once and spends time on the tests making the fastest coverage progress. In the live dashboard, run on hypothesmith, his generator of Python source code, it had found a failure in the black formatter. "This is genuinely a new bug to me, and so I'm going to have to go report that after the talk," he said.

## Who should watch

Any Python developer who writes pytest tests, especially for parsers, serialisers, data pipelines or financial code. It's one of the clearest introductions to property-based testing you'll find, from the person who maintains the main library for it.

## Related Conf42 talks

- Gil Zilberfeld on [TDD with legacy code](https://www.conf42.com/Python_2022_Gil_Zilberfeld_TDD_legacy_code) at Conf42 Python 2022.
- Mario Garcia on [generating test data for a database project](https://www.conf42.com/Python_2023_Mario_Garcia_generate_test_data_database_project) at Conf42 Python 2023.
- Everett Pompeii on [catching performance regressions](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions) at Conf42 Python 2023.

[Watch the talk on YouTube](https://youtu.be/pV-TbqqUMsA).

## Watch the talk

[Stop Writing Tests!](https://www.conf42.com/Python_2021_Zac_HatfieldDodds_stop_writing_tests_fuzzing_propertybased_testing) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
