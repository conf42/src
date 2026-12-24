# A context manager's real job is putting things back

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/context-managers-put-things-back

In short: Mason Egger (DigitalOcean) at Conf42 Python 2021 on building context managers with __enter__, __exit__ and contextlib, and handling exceptions in them

Mason Egger, Developer Advocate at DigitalOcean, used his Conf42 Python 2021 talk to take apart the with statement: what a context manager is, how to write one as a class or as a generator function, and how it should behave when the code inside it blows up. The lesson that sticks is that setting things up is the easy half. The value is in guaranteed teardown, and that only works if you saved the original state before you changed it.

It is a focused, intermediate talk on one language feature, with every example on GitHub.

## What problem does with actually solve?

You have written with open(...) as f a hundred times. Mason Egger's definition is the one worth remembering.

> "Context managers essentially are a tool built into Python that guarantee that some operation is performed after a block of code, even in the case of exception, return or exit"

He said that at Conf42 Python 2021, and framed it as Python's tidier take on try/finally. The uses go well past files: sockets, database connections, locks, global state, mocking in tests, logging, and the PPB game engine, which he describes as basically one giant context manager that opens a display on the way in and tears it down on the way out.

## The class version, and a bug you can see

The class implementation needs two dunder methods. __enter__ takes only self, runs before the block, and whatever it returns lands in the variable after as. __exit__ runs after the block.

His demo is a YellingText class that hijacks sys.stdout.write so that everything prints in upper case. With an empty __exit__, the text inside the block yells, and so does the line printed after it, and every line after that. The context ended and the side effect did not. The fix is the line he stresses: in __enter__, stash the original sys.stdout.write on self, and in __exit__, put it back. If you modify anything system-wide and do not keep a copy, you have no way home.

## When should __exit__ swallow an exception?

__exit__ receives three arguments: the exception class, the exception instance and the traceback. Return True and the exception is suppressed. Return anything else and it propagates until something catches it or the program dies. His example checks for the generic Exception, prints a message and returns True, so execution carries on with the yelling switched off. He is quick to say that catching the parent of all exceptions is a little odd. In practice you would pick something specific, such as a file-not-found error, and decide whether a failed close is worth crashing the whole program over.

## Parameters go in __init__

Since __enter__ only takes self, arguments such as a filename and mode go through the constructor. The with statement calls __init__ first, then __enter__. He shows this by reimplementing open as a FileOpen class: store the name and mode, open the handle in __enter__ and return it, close it in __exit__. The calling code looks the same as the built-in.

## contextlib: yield is the dividing line

For something lighter than a class, decorate a generator with contextlib.contextmanager. Everything before the yield is the enter, the yielded value is what as receives, and everything after it is the exit. His mirror-image Whisper example lowercases stdout. Wrapping the yield in try/finally gives you the exception handling, and the demo shows a nice detail: the exception message printed inside the handler comes out lowercase, because the whisper is still active until the finally block restores the original writer.

## Who should watch

Python developers who use with every day but have never written their own, and anyone who has written test mocks that leak into the next test. If you know __exit__'s return value semantics by heart, you can skip it.

## Related Conf42 talks

- Jason C. McDonald on [multiple inheritance and mixins](https://www.conf42.com/Python_2021_Jason_C_McDonald_Whose_Method_Is_It_Anyway), also at Conf42 Python 2021.
- Andrew Knight on [how decorators work](https://www.conf42.com/Python_2022_Andrew_Knight_how_decorators_function) at Conf42 Python 2022.
- Cheuk Ting Ho on [designing a Pythonic query language API](https://www.conf42.com/Python_2021_Cheuk_Ting_Ho_how_to_be_pythonic_query_language), also at Conf42 Python 2021.

[Watch Mason Egger's talk](https://www.conf42.com/Python_2021_Mason_Egger_context_managers)

[Watch the talk on YouTube](https://youtu.be/py7GXsgycUs).

## Watch the talk

[The Enters and Exits of Context Managers](https://www.conf42.com/Python_2021_Mason_Egger_context_managers) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
