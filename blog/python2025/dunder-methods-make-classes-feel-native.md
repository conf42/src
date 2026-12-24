# Dunder methods make your classes feel built in, if you show restraint

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/python2025/dunder-methods-make-classes-feel-native

In short: Eti Ijeoma of Manufactured Networks at Conf42 Python 2025 on using __add__, __eq__, __iter__ and friends to make custom classes intuitive, and when not to.

Add two of your own objects in Python and you get a `TypeError`. Add two NumPy arrays and it just works. At Conf42 Python 2025, [Eti Ijeoma](https://www.conf42.com/Python_2025_Eti_Ijeoma_python_dunder_methods), a software engineer at Manufactured Networks, explained that the difference is a handful of double-underscore methods, built a small `Point` class to prove it, and then spent a welcome chunk of the talk on when you should leave them alone.

It is a beginner-to-intermediate talk. If you already write `__getitem__` without thinking, the value is in the list of things not to do at the end.

## The interpreter is calling your methods all along

Ijeoma's framing is that dunder (or "magic") methods are not magic at all. They are hooks the interpreter calls at defined moments. `len(x)` calls `x.__len__()`. `print(x)` asks `__str__` or `__repr__` what to show. `a + b` looks for `__add__`. Once you see that, the libraries you use every day look different: NumPy makes array addition read like arithmetic through `__add__`, and SQLAlchemy lets you write filters with `==` because its column objects implement `__eq__` to build SQL instead of returning a boolean.

One rule she stresses early: you can't invent your own. Writing `__custom__` on a class does nothing, because Python only calls the names it already knows. The full list lives in the Python data model documentation.

## A Point class, one operator at a time

The demo grows a `Point` step by step, and each step fixes a visible annoyance:

- `__init__` stores x and y, as usual.
- Printing shows the default type and memory address, which helps nobody, so `__repr__` returns something like a point at 2 and 3.
- Adding two points raises "unsupported operand types", so `__add__` adds the coordinates and returns a new `Point`.
- Two points with the same coordinates compare as not equal until `__eq__` compares x and y.
- `__mul__` scales a point by a number.
- `__iter__` makes the point iterable, so you can loop over its coordinates like a native collection.

Nothing here is exotic, and that is the point: six short methods and the class behaves like it shipped with the language.

## The don't list is the best part

Ijeoma argues that dunders make code clearer only when the operator means what readers expect. Her anti-patterns:

- A `Calculator` whose `__add__` multiplies. Technically legal, practically a trap.
- Implementing `__call__` because you can, especially when calling the object quietly adds numbers.
- Making up dunder names, which Python will never call and colleagues will puzzle over. Use a regular method.
- Implementing every dunder on one class until nobody can predict what an operator does.
- Trading readability for cleverness. It may look cool; it will be hard to maintain.

Her examples of good fits are domain ones: `__add__` in a graphics library where adding vectors is natural, `__eq__` in a game library for collision checks. Operator overloading is a promise about meaning, and the talk is really about keeping that promise.

## Who should watch

Python developers who write libraries or internal SDKs and want their objects to read like the standard library, and anyone who has met a surprising `+` in a codebase and wants vocabulary for the code review. Seasoned library authors can skim to the anti-patterns.

## Related Conf42 talks

- [How to be Pythonic? Design a Query Language in Python](https://www.conf42.com/Python_2021_Cheuk_Ting_Ho_how_to_be_pythonic_query_language) by Cheuk Ting Ho of TerminusDB at Conf42 Python 2021, which takes operator tricks all the way to a DSL.
- [The Enters and Exits of Context Managers](https://www.conf42.com/Python_2021_Mason_Egger_context_managers) by Mason Egger of DigitalOcean at Conf42 Python 2021, on `__enter__` and `__exit__`.
- [How Decorators Function](https://www.conf42.com/Python_2022_Andrew_Knight_how_decorators_function) by Andrew Knight of Applitools at Conf42 Python 2022, another piece of Python that looks like magic until you see the mechanism.

[Watch Eti Ijeoma's talk](https://www.conf42.com/Python_2025_Eti_Ijeoma_python_dunder_methods) or the [YouTube recording](https://youtu.be/aK1p4WANtbE).

## Watch the talk

[The Hidden Potential of Python's Dunder Methods](https://www.conf42.com/Python_2025_Eti_Ijeoma_python_dunder_methods) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
