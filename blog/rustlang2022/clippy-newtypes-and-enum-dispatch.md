# Zero-cost means zero extra cost, and a dozen ways to collect on it

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/rustlang2022/clippy-newtypes-and-enum-dispatch

In short: Tim McNamara (AWS) at Conf42 Rustlang 2022 on idiomatic Rust tips, from Clippy pre-commit hooks and newtypes to enum dispatch

A zero-cost abstraction is not free; it is just something you could not have written better by hand. Tim McNamara, Senior Software Engineer at AWS, opens his Conf42 Rustlang 2022 talk with that definition and then spends half an hour on practical ways to write Rust that stays fast and stays readable for the next person on the team.

It is a tips talk built from before-and-after code, so it rewards having an editor open.

## What does zero-cost actually promise?

McNamara said at Conf42 Rustlang 2022: "So zero cost, in the sense of zero cost abstractions actually means zero additional cost." He suggests zero marginal cost as the more precise phrase, and adds the trade-off that makes Rust Rust: the cost is measured at runtime, so it is fine for builds to take longer if the program runs faster.

His three go-to references are the Rust API Guidelines, the Clippy lint index (hundreds of checks, each with an explanation) and the idiomatic-rust repository.

## Idioms are for your teammates

McNamara said at Conf42 Rustlang 2022: "Programming is a team sport, and writing software is easier than reading software." So follow the conventions. Java-style getters and setters mostly do not belong in Rust, with an exception for wrapper types like the NonZero integers or Cell, where a get method returning the inner value makes sense. Use the as, to and into naming conventions for conversions.

The underrated one: eagerly implement the common traits (PartialEq, Clone, Hash) on your public types. Because of the orphan rule, your users cannot implement a foreign trait for your foreign type; their only way out is a newtype wrapper, which is just annoying.

He also shares his git pre-commit hook: cargo fmt check, then cargo check, then Clippy, in that order of cost, with an environment variable escape hatch for when you really need to commit something broken.

## Small changes that help callers

Accept a string slice rather than a reference to a String, and a slice rather than a reference to a boxed value. Deref coercion means callers holding the owned type can still call you, so the narrower signature costs nobody anything.

For generic functions, he shows a monomorphisation trick: keep the generic public function as a thin shim that converts its input and calls a private non-generic inner function marked not to inline. Only the shim gets copied per type; the body exists once.

## Make the compiler do the testing

He nudges towards formal methods via the cheapest possible entry point, readme-driven development: write the document describing how the program should behave before writing it. Then property testing with the proptest crate, and fuzzing, which he says is far easier than it sounds.

The type-system tips are the strongest section:

- **Newtypes.** Two thermometers both read 20, one in Celsius and one in Fahrenheit, and the naive average is 44. Wrapping f32 in unit types turns that logic bug into a compile error, which is the better failure.
- **Return enums, not booleans.** A bool ten lines after the call that produced it tells you nothing; a two-variant enum documents itself.
- **Make illegal states unrepresentable.** Instead of a validate method people forget to call, put validation in the constructor and return a Result. His example is a building whose height must be non-zero.
- **Option around a reference is free.** References are never null, so the compiler uses the spare bit pattern and the Option takes no extra space.
- **Do not fake inheritance with Deref.** It is a known antipattern; use a trait with a default method or write the facade by hand.

## The third kind of polymorphism

Everyone knows generics (static dispatch) and trait objects (dynamic dispatch). McNamara argues for a third: an enum that lists every concrete type, matched in the calling code. The enum_dispatch crate removes the boilerplate, and he cites its benchmarks showing around ten times speed-ups even over the static dispatch case. He pairs it with design advice: if your trait needs more than two or three methods implemented, it is probably too broad. Most standard library traits need just one.

## Who should watch

Rust developers past the borrow-checker stage who want their code to read like the ecosystem's. Beginners get a lot from the newtype and constructor sections; experienced Rustaceans will likely argue with at least one tip, which he explicitly invites.

## Related Conf42 talks

- Joe Skeen on [unit testing in Rust](https://www.conf42.com/Rustlang_2023_Joe_Skeen_love_unit_testing) at Conf42 Rustlang 2023.
- Shriram Balaji on [rustc, symbols and static libraries](https://www.conf42.com/Rustlang_2024_Shriram_Balaji_unlinked_rustc_symbols), for what monomorphisation leaves in your binary.
- Andrei Marinica on [pushing Rust to the limit in a blockchain environment](https://www.conf42.com/Rustlang_2022_Andrei_Marinica_blockchain_environment), where the never type and monomorphisation go much further.

[Watch Tim McNamara's talk](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions)

[Watch the talk on YouTube](https://youtu.be/2Py4tQWBrkg).

## Watch the talk

[Get maximum benefit from zero-cost abstractions](https://www.conf42.com/Rustlang_2022_Tim_McNamara_maximum_benefit_zerocost_abstractions) at Conf42 Rustlang 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
