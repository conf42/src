# Pythonic code is a quality bar, and linters are the lint filter

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/pythonic-code-pep8-linters-idioms

In short: Ammara Laeeq at Conf42 Python 2021 on what makes code Pythonic, how the Zen of Python, PEP 8 and linters enforce it, and the idioms worth adopting

Writing Python and writing Pythonic code are not the same thing, and the gap shows up in maintenance budgets. At Conf42 Python 2021, [Ammara Laeeq](https://www.conf42.com/Python_2021_Ammara_Laeeq_tools_tips), a Python developer from Pakistan with more than six years in the language, made the case that idiomatic code is a quality signal, showed the three tools that keep a codebase honest (the Zen of Python, PEP 8 and linters), and finished with a long run of before-and-after idioms.

It's a fundamentals talk, pitched at developers who came to Python from C++ or Java and still write it with an accent.

## What makes code Pythonic?

"Any program, function or block of code that follows style guidelines and make use of Python's unique capabilities or language features is said to be pythonic code," Ammara Laeeq said at Conf42 Python 2021. She ties it to code quality, which she defines in three parts: it does what it's supposed to do, it has no known defects (her analogy is a detergent that's fine on everyday laundry and useless on a hard stain), and it's readable, maintainable and extendable. The last one matters most, because the person who wrote the code won't be around to maintain it forever. Bad quality costs you clarity, efficiency (maintenance costs skyrocket) and your credibility as a programmer.

## Three tools, from philosophy to enforcement

**The Zen of Python.** Tim Peters' aphorisms, printed by typing import this in a shell, and sung as lyrics by Barry Warsaw in May 2020. She walks through the practical ones: explicit is better than implicit (name variables for what they hold), flat is better than nested (itertools.product instead of nested loops), errors should never pass silently unless explicitly silenced.

**PEP 8.** One statement per line, four spaces per indentation level, spaces over tabs, 79 characters per line and 72 for comments and docstrings (PEP 257 covers docstrings), imports at the top and one per line with standard library first, then third party, then your own, and no wildcard imports. Pick one string quote style and stick to it. Naming gets a full checklist: short lowercase modules, PascalCase classes without the word Class, an Error suffix on exceptions, SNAKE_CASE constants, self and cls as first arguments, a trailing underscore to dodge keywords (class_, not clss), and one or two leading underscores for non-public and name-mangled attributes. She also recommends a single point of return per function, which is more of a house preference than PEP 8, and early-return fans will have opinions.

**Linters.** Her best analogy: lint is what sticks to clothes in the washing machine, and the lint filter is what saves them. She splits lint into logical (errors, dangerous patterns, unintended results) and stylistic (convention violations), then maps the tools: IDEs mostly stylistic, Pylint both, pycodestyle stylistic, pydocstyle for docstrings, PyFlakes logical.

## When should the linter run?

She weighs three moments: as you write, when you check in, and when tests run. Linting only at test time means a big pile of fixes a couple of times a sprint. Her pick is the daily check-in. "So in my opinion, the best choice is to use the option of when it's checked in," she said, because half an hour at the end of the working day keeps quality up with the least effort.

## The idioms

The second half is a catalogue, each with the non-idiomatic version first:

- Swap with a, b = b, a, no temp variable.
- Don't compare to True, False or None with ==; use is not rather than not ... is; treat empty sequences as false.
- Replace chains of or comparisons with in.
- Loop with for element in my_list, reversed() for backwards, enumerate() when you need the index.
- for ... else for search loops, so the else runs only when the loop never broke.
- iter() with a sentinel and functools.partial to read a file in 32-byte chunks.
- startswith and endswith over slicing, join over += in a loop.
- Context managers for files, locks, ignoring a specific OSError, redirecting stdout and temporary decimal contexts.
- List multiplication, star-unpacking with _ as a throwaway, list comprehensions and dictionary idioms.

Her closing caveat is the right one: these are powerful constructs, to be used where they help, not for the sake of using them.

## Who should watch

Developers in their first year or two of Python, team leads writing a style guide, and anyone who still writes for i in range(len(x)). Seasoned Pythonistas will know most of it, though the for-else and iter-with-sentinel sections catch plenty of people out.

## Related Conf42 talks

- Matt Harrison on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) at Conf42 Python 2021.
- Mason Egger on [context managers](https://www.conf42.com/Python_2021_Mason_Egger_context_managers) at Conf42 Python 2021, the longer version of one of her idioms.
- Alex Sharypov on [improving application code quality](https://www.conf42.com/Python_2024_Alex_Sharypov_improve_application_code_quality) at Conf42 Python 2024.

[Watch the talk on YouTube](https://youtu.be/BPPiWpRN1g0).

## Watch the talk

[Idiomatic Python: Tools and Tips](https://www.conf42.com/Python_2021_Ammara_Laeeq_tools_tips) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
