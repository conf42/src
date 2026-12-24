# Split every Java class in two and your system gets easier to read

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/data-oriented-programming-java-split-code-data

In short: Yehonathan Sharvit (Cycognito) at Conf42 Enterprise Software 2021 on data-oriented programming in Java, separating code from immutable data

Most object-oriented systems aren't hard to run, they're hard to understand. Yehonathan Sharvit, Clojure Wizard at Cycognito and author of the book Data-Oriented Programming, uses his Conf42 Enterprise Software 2021 talk to show two principles that cut that cost in a plain Java codebase: keep code and data in separate classes, and never mutate the data.

It's a short, focused talk, the core of the book in about twenty minutes, with Java examples rather than Clojure ones.

## Which kind of complexity is he fighting?

Yehonathan separates two meanings of the word. Computational complexity is the CPU and memory a program needs. System complexity is what it costs a human brain. "computational complexity is the time it takes to run a program, and system complexity is the time it takes to understand a program," Yehonathan Sharvit said at Conf42 Enterprise Software 2021. Data-oriented programming goes after the second one.

His example is the library management system every OO course draws: a Library with a Catalog and user management, Books with BookItems and Authors, Librarians and Members, BookLendings. The UML looks reasonable until you count. The Library class connects to six others, and the diagram mixes association, composition, inheritance and usage arrows. That is a lot to hold in your head before you've read a line of code.

## Principle one: data classes and code classes

Split each class into a data class (fields, getters, nothing else) and a code class (static methods only, no state). Library becomes LibraryCode and LibraryData, Catalog becomes CatalogCode and CatalogData, and so on.

The tangled graph turns into two disjoint ones, each with tighter rules. On the code side the only relationship left is usage and every method is stateless. On the data side only association and composition remain. Instead of asking an Isaac Asimov object for its full name, you pass the Asimov data object to a static full-name method on the author code class, and the data travels as an explicit argument.

## Principle two: data that cannot change

The second source of complexity is the question every Java developer has asked: did that method just mutate my object? Yehonathan's example is a static method that uppercases an author's last name. From the call site you can't tell whether the original Asimov object still has a lowercase name, so people make defensive copies.

Multithreading makes it worse. A naive borrow method checks whether a member is blocked, then lends the book. A context switch between those two lines and another thread can block the member in the meantime. The usual fix is locks, and locks bring their own risk of deadlocks.

Immutable data removes both problems: no surprise mutations, no defensive copies, thread safety by default. For representing it in Java he offers two routes, with a dig at the ecosystem: "any problem in Java could be solved with Java annotations." Project Lombok's value annotation generates the constructor, private immutable fields, toString, hashCode and equals. Or use records, which he points to as arriving with Java 14, a native JVM implementation with no third-party code generation.

## What the book adds

He closes with what didn't fit in the slot: persistent collections that make new versions without deep copies, representing data as maps and processing it with general-purpose functions (map, filter, reduce, group by), polymorphism without inheritance, managing application state as immutable data with optimistic locking instead of mutexes, and flexible database access.

## Who should watch

Java developers who suspect their class diagrams are working against them, and anyone who's been told to try a functional style but wants it on familiar ground. If you already write Clojure, this is the story you know, retold for the people next door.

## Related Conf42 talks

- Naresha K on [good practices with Groovy and Kotlin](https://www.conf42.com/Enterprise_Software_2021_Naresha_K_groovy_kotlin_good_practices), from the same event.
- Victor Rentea on [the perfect code review](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review), also at Conf42 Enterprise Software 2021.
- Nicolas Frankel on [going from imperative to reactive](https://www.conf42.com/Enterprise_Software_2021_Nicolas_Frankel_imperative_reactive).

[Watch Yehonathan Sharvit's talk](https://www.conf42.com/Enterprise_Software_2021_Yehonathan_Sharvit_data_oriented_programming)

[Watch the talk on YouTube](https://youtu.be/Vz9rkr_p3Ts).

## Watch the talk

[Data-Oriented programming](https://www.conf42.com/Enterprise_Software_2021_Yehonathan_Sharvit_data_oriented_programming) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
