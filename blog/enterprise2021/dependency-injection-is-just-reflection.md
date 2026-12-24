# Dependency injection is not magic, it's reflection with good manners

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/enterprise2021/dependency-injection-is-just-reflection

In short: Mark Hendriks (Ordina JTech) at Conf42 Enterprise Software 2021 on building a dependency injection framework from scratch with the Java reflection API

Spring's `@Autowired` and Jakarta EE's `@Inject` feel like magic until you write one yourself. At Conf42 Enterprise Software 2021, Mark Hendriks, software architect at Ordina, live-codes a small dependency injection framework in plain Java with zero outside dependencies, covering field, constructor and setter injection plus singletons. It's all the reflection API, which has been in Java pretty much since the beginning.

## What is inversion of control, really?

Hendriks keeps the definition short: an outside entity, a container or framework, wires together the dependencies a class needs and passes them in, instead of the class calling `new` itself. Pass a dependency through the constructor and you are already doing dependency injection; a framework just automates it, via constructors, fields or setters.

He built his own framework to understand how the big ones do it, and named it the Injectinator, after the Phineas and Ferb villain who adds -inator to everything.

"I'm just an engineer and I'm terrible at naming things," Mark Hendriks said at Conf42 Enterprise Software 2021.

## Step 1: an annotation and a syringe

Rather than depend on `@Inject`, he writes his own `@InjectMe` annotation. Two things matter. Retention must be runtime, because reflection reads it while the program runs. The target must be constructors, fields and methods (there's no setter target; a setter is just a method).

Next, a configuration interface, the Syringe, maps an interface to its implementation class in a `HashMap`. Here the logger interface maps to a concrete logger class. He adds an `asSubclass` check on registration even though generics already enforce it, to fail fast, and throws an `IllegalArgumentException` if no implementation is registered for a type.

## Step 2: field injection

The core is short. Create an instance of the target class, loop over `getDeclaredFields()` (not `getFields()`, which only returns public ones, and you want private fields to work), and for each field carrying `@InjectMe`, call `setAccessible(true)` and set the value. The value comes from a recursive call to inject itself, asking the Syringe for the implementation class first, because the dependency may have dependencies of its own.

The first run fails with a NullPointerException for an honest reason: he forgot to call the Syringe's configure method. Live coding at its most relatable.

## Step 3: constructors and setters

Constructor injection loops over the public constructors, finds the annotated one, reads its parameter types, recursively builds an implementation for each, and calls that constructor with the resulting array.

Setter (method) injection loops over the public methods and invokes the annotated ones with a recursively built argument. To avoid an index-out-of-bounds on the parameter list, he adds the JavaBeans checks: the method name starts with set and takes exactly one parameter.

His warning is worth remembering in any framework: if a setter call fails after construction, you can end up with a half-built object. Constructor injection fails loudly instead, so you never get a half-constructed instance.

## Step 4: singletons

Spring hands out singletons by default; the Injectinator so far creates a new instance every time, which he proves with a call counter in the logger that reads one in both of two separate objects. The fix is an enum, InjectionType, with NEW and SINGLETON values, added as the annotation's `value()` with NEW as the default, plus a map of already-built instances. Mark a setter as singleton and the counter goes to two: both objects now share one logger.

He tested on Java 8, 11 and 15 and says the version doesn't really matter, since it's all reflection. In the spirit of a demo, exceptions are simply rethrown, with a clear request not to do that in production.

## Who should watch

Java developers who use Spring or CDI daily and want to know what happens under the annotation, and anyone who has avoided the reflection API because it looked scary. Not for you if you've already read a DI container's source code.

## Related Conf42 talks

- Naresha K on [Effective Java with Groovy and Kotlin](https://www.conf42.com/Enterprise_Software_2021_Naresha_K_groovy_kotlin_good_practices) at the same event.
- Yehonathan Sharvit on [data-oriented programming](https://www.conf42.com/Enterprise_Software_2021_Yehonathan_Sharvit_data_oriented_programming).
- Victor Rentea on [code review](https://www.conf42.com/Enterprise_Software_2021_Victor_Rentea_code_review).

[Watch Mark Hendriks's talk](https://www.conf42.com/Enterprise_Software_2021_Mark_Hendriks_dependency_injection_framework)

[Watch the talk on YouTube](https://youtu.be/mdPIvdgFxMU).

## Watch the talk

[Let's build our own Dependency Injection framework!](https://www.conf42.com/Enterprise_Software_2021_Mark_Hendriks_dependency_injection_framework) at Conf42 Enterprise Software 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
