# Reference counts free most Python objects. Cycles need the collector

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/cpython-reference-counting-garbage-collector

In short: Nisarg Shah (Fountain9) at Conf42 Python 2021 on how CPython allocates memory, counts references and uses a generational collector to break cycles

Python has no free(), and most of the time it doesn't need one: an object dies the moment nothing points to it. At Conf42 Python 2021, [Nisarg Shah](https://www.conf42.com/Python_2021_Nisarg_Shah_memory_understanding), then a computer science undergraduate and Software Developer Intern at Fountain9, walked through how CPython stores objects, how reference counting frees them, and why a second, generational garbage collector exists to clean up the reference cycles counting can never catch.

It's an introductory internals talk, built on the CPython developer guide's garbage collector design page, which he recommends reading next.

## What is a Python object, in memory terms?

Everything is an object. Assign 9 to a variable and CPython creates an object with a unique id, a type, a value and a reference count; id() and type() show the first two. Objects and instance variables live on the heap, while each function call gets a stack frame that is destroyed when it returns. Because objects nest freely (lists in dicts in lists), allocation has to be both smart and fast, which is the job of pymalloc, CPython's allocator sitting on top of the general-purpose one.

Why not let developers manage it? Long-running processes with hundreds of objects need a lot of memory, and freeing the wrong object by hand means a crash and a long debugging session. Automatic tracking takes that off the programmer.

## Watching the reference count move

His examples run on Python 3.8.5. Bind 19 to a, then b = a, and id(b) matches with a count of two. Then c = 19 lands on the same object too and the count reaches three, which works because CPython caches small integers, so treat that one as an implementation detail rather than a rule. Check with sys.getrefcount and you get four, not three, because passing an object into a function adds a reference for the duration of the call. Copy a list with copy.copy and the ids differ: a new object. Rebind l1 to a new list and its id changes.

The count goes up on assignment, on appending an object into a container and on passing it as an argument, and down on del and when a function's locals go away. When it hits zero the object is freed immediately, which he names as the algorithm's big advantage. Globals keep their count above zero until the program ends.

## Why reference counting isn't enough

A list that appends itself, or two objects pointing at each other, never reach zero, even after the rest of the program has forgotten them. Reference counting can't see cycles, so CPython adds a generational, trace-based collector. "Now, one thing to note is that this algorithm does not run in real time," Nisarg Shah said at Conf42 Python 2021. It runs periodically, while reference counting runs on every change.

New objects go into generation 0. When the collector runs, survivors move to generation 1 and then generation 2, where long-lived objects stay until the program exits. Each generation has its own counter and threshold, and crossing a threshold triggers a scan of that generation.

## How the collector finds a cycle

This is the most useful part. For a scan, every container object gets a second counter, gc_refs, initialised from its real reference count. The collector then walks the objects and subtracts every reference that comes from inside the group being scanned. Whatever is still above zero is referenced from outside, so it's alive. Zero doesn't yet mean garbage, only that nothing outside points at it directly, so those objects move to a tentatively unreachable list.

A second pass, driven by each type's tp_traverse, starts from the objects known to be alive and pulls back anything they can reach. In his four-link example, links two and three are rescued because link one, held by a variable, reaches them. Link four, referenced only by itself, stays unreachable and is freed.

For hands-on follow-up he points to gc.collect() and gc.garbage, the devguide's design document and Medium's Python memory model posts.

## Who should watch

Python developers who have never looked below the object model, people chasing memory growth in long-running services, and anyone preparing for interviews where the question about reference cycles will come up. CPython core developers will know all of it.

## Related Conf42 talks

- Liam Conroy Hampton on [memory management](https://www.conf42.com/Golang_2023_Liam_Conroy_Hampton_memory_management) at Conf42 Golang 2023, how Go handles the same problem.
- Yonatan Goldschmidt on [low-overhead application profiling with eBPF](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf) at Conf42 Python 2022.
- Ranjan Mohan on [Python performance best practices](https://www.conf42.com/Python_2021_Ranjan_Mohan_performance_best_practices_pep) at Conf42 Python 2021.

[Watch the talk on YouTube](https://youtu.be/K_YGDX5VhUo).

## Watch the talk

[Python Memory Understanding](https://www.conf42.com/Python_2021_Nisarg_Shah_memory_understanding) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
