# Python 3.12 in one sitting, from type statements to a GIL per interpreter

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/python-312-tour-typing-fstrings-speed

In short: Dmitrii Ivashchenko (MY.GAMES) at Conf42 Python 2024 on Python 3.12's typing syntax, freed-up f-strings, faster asyncio and the new monitoring API.

Python 3.12 is the release where `TypeVar` boilerplate and f-string quote juggling went away. At Conf42 Python 2024, Dmitrii Ivashchenko, Software Engineer at MY.GAMES, toured the release in four areas (typing, syntax, performance and debugging), PEP by PEP, with a before-and-after code sample for nearly every change.

It's a brisk changelog talk rather than an exploration of internals, and that is the point: half an hour of it beats reading What's New end to end.

## Typing finally gets its own syntax

PEP 695 is the headline. Instead of declaring `T = TypeVar('T')` and inheriting from `Generic[T]`, you write the type parameter in square brackets: `def max[T](args: Iterable[T]) -> T` and `class List[T]`. The same PEP adds the `type` statement for aliases, so `type Point[T] = tuple[T, T]` replaces the `TypeVar` dance, and the parameters can be a `ParamSpec`, a `TypeVarTuple`, a bounded type variable (a sequence of hashables) or a constrained one (a sequence of ints or strings).

Aliases are also lazily evaluated. His example sets `type Alias = 1/0`, and the `ZeroDivisionError` only fires when you touch `__value__`. That laziness is what makes mutually recursive aliases practical.

Two smaller ones you'll use often: PEP 692 lets `**kwargs` be typed precisely with `Unpack` on a `TypedDict`, instead of a vague union, and PEP 698 adds `@override`, so a type checker flags the child class that thought it was overriding `get_color` but actually defined `get_colour`.

## f-strings stop fighting you

PEP 701 rebuilt f-string parsing, and the result is mostly the removal of annoyances. You can reuse the same quote type inside the braces, nest f-strings as deep as you like, spread expressions over multiple lines with comments, and use backslashes and Unicode escapes such as joining a list with a newline or a black heart suit. Error messages now point at the exact spot in the f-string and even suggest the missing comma. Separately, `itertools.batched` arrives, so you can stop pasting your own chunking helper into every project.

## Where did the speed come from?

His figures, from the release notes and benchmarks he cites:

- **asyncio**: up to 75% faster in benchmarks, with faster socket writes, faster task creation and `current_task` reimplemented in C, which he says is four to six times faster on its own.
- **inspect and typing**: `inspect.getattr_static` is 2 to 6 times faster and `isinstance` checks against protocols 2 to 20 times faster, though protocols with 14 or more members can get slower.
- **Comprehension inlining** (PEP 709): list, dict and set comprehensions no longer create a throwaway function object and run up to twice as fast, with a small catch around iterating `locals()`.
- **Other**: experimental BOLT optimizer support, regex substitutions 2 to 3 times faster, and faster `super()` calls.

Then the one that made headlines. Dmitrii Ivashchenko said at Conf42 Python 2024: "Each Python interpreter now gets its own global interpreter lock." PEP 684 lets sub-interpreters run in parallel across cores, but in 3.12 only through the C API; he expected a Python API in 3.13, and it eventually shipped in 3.14 as `concurrent.interpreters`.

He is refreshingly frank about the niche items. PEP 683's immortal objects skip reference counting for objects such as `None`, which helps very large applications like Django deployments with lots of users, but "Still, this cool feature is only useful for a few Python projects." PEP 688 exposes the buffer protocol to Python with `__buffer__` and `__release_buffer__`, great for sharing memory with C extensions and something most Python users will never touch.

## Better errors, cheaper debuggers

The debugging section is where 3.12 is kindest to beginners. A `NameError` inside a method now suggests `self.blech`, a forgotten standard library import gets a hint, `import a.y.z from b.y.z` asks whether you meant `from ... import ...`, and importing `chainmap` from `collections` suggests `ChainMap`.

For tool authors, PEP 669 adds `sys.monitoring`, a low-impact API where profilers, debuggers and coverage tools register callbacks only for the events they care about. "Debugging and coverage can now be nearly overhead free," he said.

## Who should watch

Anyone still on 3.11 or older planning an upgrade, and library authors who want the typing changes in their heads before they meet them in a pull request. If you already read the release notes line by line, this is a fast recap.

## Related Conf42 talks

- Chaur Wu's [Functor Zoo](https://www.conf42.com/Python_2024_Chaur_Wu_functor_zoo), on typed functional patterns in Python.
- Dan D'Avella on [writing Python codemods](https://www.conf42.com/Python_2024_Dan_DAvella_writing_python_codemods_fun_profit), useful when an upgrade means rewriting a lot of code.
- Everett Pompeii on [catching performance regressions in Python](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions).

[Watch Dmitrii Ivashchenko's talk](https://www.conf42.com/Python_2024_Dmitrii_Ivashchenko_latest_features_python_312)

[Watch the talk on YouTube](https://youtu.be/-B11--3JNBU).

## Watch the talk

[Exploring the Latest Features of Python 3.12](https://www.conf42.com/Python_2024_Dmitrii_Ivashchenko_latest_features_python_312) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
