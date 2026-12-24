# Four Swift features that quietly do something else, explained in SIL

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/mobile2022/obscure-swift-sil-autoclosure-default-values

In short: Pawel Lopusinski (Glovo) at Conf42 Mobile 2022 on four Swift surprises, from structs turning into NSObjects to autoclosure retain cycles

A pure Swift struct with no inheritance can pass an `is NSObject` check, and that is one of the tamer findings in this talk. At Conf42 Mobile 2022, Pawel Lopusinski, iOS Developer at Glovo with about nine years of iOS behind him, took four everyday Swift features, bent them until they looked broken, then read the Swift Intermediate Language (SIL) to show why they actually behave as designed.

Bring a coffee; this one rewards attention. All samples come from Swift 5.5.1.

## What is SIL, and how do you read it?

SIL is the intermediate step between your Swift source and the binary, where the compiler optimises and synthesises the generated parts, such as Codable conformances. Lopusinski uses SIL Inspector by Alex Blewitt (tip: it did not work when run from Xcode for him, but the built binary runs fine standalone) and Matt Godbolt's Compiler Explorer in the browser, which maps code to assembly.

## How does a struct become an NSObject?

Swift has no base type; Objective-C has NSObject and `id`. Swift's `Any` holds anything, `AnyObject` only classes. Cast an Int to NSNumber and bridging kicks in: the object is both NSNumber and Int, and also passes as Float, because the runtime checks whether the value can be represented without losing precision, not what it originally was. A 1.5 is a Float but not an Int.

Then the custom types. Assigning a plain struct to `AnyObject` fails, but the error comes with a fix-it suggesting an explicit cast, and once applied it compiles. Ask whether that struct is an NSObject and the answer is yes. The Swift source explains it: classes are passed to Objective-C unchanged, types conforming to a private bridging protocol use their own bridging, and anything else gets boxed in an NSObject subclass. The reason is Swift Evolution proposal 116, which changed `id` to import as `Any` instead of `AnyObject`, so structs could go straight into things like an NSError user info dictionary.

## Why does an autoclosure leak?

`@autoclosure` wraps the entire expression in a closure, so it may run later, more than once, or never. Pawel Lopusinski said at Conf42 Mobile 2022: "Whenever we see a method being called, we assume that it happens immediately." Autoclosure breaks that assumption, and Xcode's autocomplete just shows a plain String parameter.

His example: a class sets up a closed-source SDK in its init and passes it a method call on self through an escaping autoclosure. Because the whole expression is wrapped, self is captured strongly, and the class also holds the SDK strongly: a retain cycle. The usual weak-self closure, called inline, does not fix it. SIL shows your inner closure captures self weakly, but the generated autoclosure around it still captures self strongly. The fix is to define the weak closure outside the autoclosure expression, so the autoclosure only captures that closure. His API advice: if you make an autoclosure escaping, name the parameter so callers can tell.

## Which default value wins in a subclass?

A `DatePrinter` with a default argument of the current date, and an `EpochDatePrinter` subclass overriding the method with a new default. Call it through a variable typed as the base class and the output looks stitched together: the subclass's implementation with the base class's default.

SIL explains why. The default value is not part of the method at all; it lives in a separate generator function chosen at the call site. The method is dispatched dynamically, but the default is picked statically from the type the compiler sees. Is that a bug? He leaves it open, noting that Kotlin rejects default values in overriding methods outright, and that protocols instead of inheritance avoid the trap.

## Can one type have two properties with the same name?

Sort of. Swift forbids overloading properties, yet a protocol with an optional `String?` requirement, a default implementation in an extension returning nil, and a conforming struct that declares a value without a type annotation gives you two. The struct's property is inferred as non-optional String, does not match the requirement, and the compiler happily uses the protocol default for it. Which value you get depends on the static type: direct access on the struct returns the string, access through the protocol existential goes through the witness table to the default nil.

Declaring the conformance in an extension gets you a near-miss warning, but stored properties cannot live in extensions, so the common pattern of declaring them in the type definition hides it. It gets nastier with third-party protocols and associated types; it was raised on the Swift forums and turned out to be required for library evolution, not a bug.

## Who should watch?

Intermediate and senior iOS developers who want to know what the compiler really does with features they use daily. Newcomers get a tour of `@autoclosure` and protocol extensions; everyone else gets a reason to open SIL Inspector.

## Related Conf42 talks

- Frank Courville on [state machines in Swift](https://www.conf42.com/Mobile_2022_Frank_Courville_swift_power_of_state_machines), also at Conf42 Mobile 2022.
- Julio Cesar Fernandez Munoz on [secure coding in iOS](https://www.conf42.com/Mobile_2022_Julio_Cesar_Fernandez_Munoz_secure_coding) at Conf42 Mobile 2022.
- Daniel Danielecki on [TypeScript's strict compiler options](https://www.conf42.com/JavaScript_2021_Daniel_Danielecki_TypeScripts_Strict_Compiler) at Conf42 JavaScript 2021.

[Watch Pawel Lopusinski's talk](https://www.conf42.com/Mobile_2022_Pawel_Lopusinski_obscure_swift)

[Watch the talk on YouTube](https://youtu.be/I0zjYWjfPkg).

## Watch the talk

[Obscure Swift](https://www.conf42.com/Mobile_2022_Pawel_Lopusinski_obscure_swift) at Conf42 Mobile 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
