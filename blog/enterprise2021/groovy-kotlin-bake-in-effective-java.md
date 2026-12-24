# Groovy and Kotlin compile in the advice from Effective Java

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/groovy-kotlin-bake-in-effective-java

In short: Naresha K at Conf42 Enterprise Software 2021 on how Groovy and Kotlin build Effective Java practices into the language, with traps for Java ports

Joshua Bloch's Effective Java tells Java developers what to do; Groovy and Kotlin were designed after it and simply do some of it for you. At Conf42 Enterprise Software 2021, Naresha K, an independent consultant and founder of the Bangalore Groovy User Group, takes five items from the book, shows the trap you hit when you port the Java solution as-is, and the idiomatic Groovy and Kotlin answer. His takeaway: when the right thing is easy, developers actually do it.

## Equals and hashCode, without the duplication

His first example is a Groovy `Product` with SKU, description and price. Two instances with identical values aren't equal, and using one as a map key and the other to look it up returns null. That's items 10 and 11 of Effective Java: obey the equals contract, and always override hashCode when you override equals, using the same fields.

The Java options both have problems. IDE generation works once, then someone adds a date of manufacture and forgets to regenerate. Apache Commons Lang's EqualsBuilder and HashCodeBuilder make you list the fields twice. Groovy's `@EqualsAndHashCode` AST transformation generates both from one declaration at compile time. Kotlin is more implicit: make it a `data class`. Both support a subset of fields, and here's the trap for entities. Include an auto-generated ID and an object before and after persisting stops being equal to itself. Key on the business key (the SKU) with `includes` in Groovy, or move the ID out of Kotlin's primary constructor into the class body.

## Internal iterators beat for-each

Item 58 says prefer for-each loops to traditional for loops, because fewer moving parts means fewer bugs. Groovy and Kotlin go a level further with higher-order functions on collections: `collect` and `inject` in Groovy, `map` and `fold` in Kotlin. His reading of the advice for these languages: favour internal iterators over external ones. Java can do this too since lambdas, but through the Streams API rather than the collections themselves.

## Null checks: two opposite fixes

Item 54 says return empty collections, not nulls. Groovy rescues you even when a colleague returns null anyway: null there is a NullObject, so calling an iterating method like `collect` or `findAll` on it gives an empty list instead of a NullPointerException (other methods still throw). Kotlin goes the other way: a non-nullable return type means returning null doesn't compile, and you must opt in with a question mark.

"life is too short for null checks," Naresha K said at Conf42 Enterprise Software 2021.

## Immutability you don't have to remember

Effective Java's checklist for an immutable class is long, and long checklists get ignored. Groovy's `@Immutable` makes fields final, drops setters and generates a map-based constructor, so you can use named arguments like length and breadth in any order. Kotlin data classes with `val` fields give the same immutability, and with named arguments the compiler reorders them to call the regular constructor, with no map involved.

## Composition without the boilerplate

Inheritance, in his words, is the number one abused feature in Java. Extending `ArrayList` to make a phone numbers type with one extra method fails the Liskov test; composition is right, but in Java it means writing a forwarding method for every list operation. Groovy's `@Delegate` and Kotlin's `by` keyword generate the forwarding for you.

## What to take away

Compiler-generated code beats IDE-generated code, because any practice that assumes code doesn't change is flawed, and the compiler regenerates on every build. Copying Java idioms into Groovy or Kotlin can walk you into traps, so learn the idiomatic way. And knowing other languages improves your Java designs even if you never ship them. He closes by asking whether Effective Java could serve as a litmus test for modern JVM languages.

## Who should watch

Java developers weighing Kotlin, Groovy users wondering what Kotlin does differently, and anyone who has reread Effective Java and wished the language did more of the work.

## Related Conf42 talks

- Mark Hendriks on [building a dependency injection framework](https://www.conf42.com/Enterprise_Software_2021_Mark_Hendriks_dependency_injection_framework) at the same event.
- Yehonathan Sharvit on [data-oriented programming](https://www.conf42.com/Enterprise_Software_2021_Yehonathan_Sharvit_data_oriented_programming), another take on immutable data.
- Nicolas Frankel on [migrating an app to the cloud with Quarkus, Kotlin, Hazelcast and GraalVM](https://www.conf42.com/Cloud_Native_2021_Nicolas_Frankel_app_migration_cloud_quarkus_kotlin_hazelcast_graalvm).

[Watch Naresha K's talk](https://www.conf42.com/Enterprise_Software_2021_Naresha_K_groovy_kotlin_good_practices)

[Watch the talk on YouTube](https://youtu.be/enIPf6_MFn4).

## Watch the talk

[Effective Java with Groovy & Kotlin - How Languages Influence Adoption of Good Practices](https://www.conf42.com/Enterprise_Software_2021_Naresha_K_groovy_kotlin_good_practices) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
