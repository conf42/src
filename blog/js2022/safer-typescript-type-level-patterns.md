# Validating a hex colour at compile time, and other TypeScript type tricks

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/safer-typescript-type-level-patterns

In short: Serhii Bilyk (catchts.com) at Conf42 JavaScript 2022 on type-level TypeScript patterns, from inference priority to compile-time hex validation

TypeScript can reject `#GGG` as a colour before your code ever runs, if you're willing to write the types for it. At Conf42 JavaScript 2022, [Serhii Bilyk](https://www.conf42.com/JavaScript_2022_Serhii_Bilyk_safer_typescript), who writes about advanced TypeScript on his blog catchts.com, worked through a series of type-level patterns that make APIs safer: underused inference tricks, key filtering, a cast-free `includes` for tuples, and recursive types that build number ranges and validate strings.

Fair warning: this is an advanced talk, delivered at speed in the TypeScript playground. If generics with conditional types make your eyes water, start with something gentler. If you answer TypeScript questions on Stack Overflow for fun, this is your evening.

## Two tricks the docs don't explain

First, `Lowercase<string>`. Applied to the general `string` type it used to do nothing, but since TypeScript 4.8 it works as a constraint: a variable typed that way errors if you assign an uppercase string.

Second, inference priority. Take select props with a generic value that must be one of the options. Pass options red and yellow with a value of green and TypeScript happily infers all three. Intersect the value's type with an empty object and its inference priority drops, so TypeScript infers the options first and then rejects green. The same `T & {}` intersection also means non-nullable, and TypeScript itself redefined the built-in `NonNullable` utility that way. Bilyk points to a Stack Overflow answer and a post on his blog for the why.

## Accept only the keys whose values are strings

A common question: a function should take an object and only those property names whose values are strings. He builds it from two popular utilities, `Values` (a union of all values) and a filter that keeps keys whose value extends a given type. The detail that makes it work is an intersection telling the compiler that the object's value at that key really is a string, so inside the function you get string methods like `charAt` and `includes`, and with a number filter, `toFixed` and `toLocaleString`.

## Why does includes fail on readonly tuples?

Someone asks once a week, he says. Instead of an `as` assertion, he curries it: a `withTuple` function captures the tuple with a rest parameter for inference and returns a type guard. After the check, the string narrows to the tuple's members.

## Interfaces aren't a matter of taste

His most opinionated point: "using interfaces in typescript is more safer than using types," Serhii Bilyk said at Conf42 JavaScript 2022. Use `type` for aliases and utilities, `interface` for object shapes. The reason is index signatures. A function taking `Record<string, unknown>` may mutate whatever it's given. An object typed with a `type` alias passes straight in and can be mutated, by you or by the colleague who joins a year later and likes mutation. An interface isn't indexed by default, so TypeScript rejects the call. He's seen this cause runtime errors and production bugs.

## Recursion: ranges, coordinates and a hex validator

Tail-recursion optimisation in recent TypeScript versions lets a recursive type build a range of numbers up to around 1,000, where older versions gave up after a few dozen. The pattern: keep an accumulator tuple and stop when its length matches the target.

The same idea handles repeated patterns that template literal types can't express directly, such as coordinate strings with comma-separated pairs joined by semicolons. He generates a union of valid lengths, two numbers, four, six, never odd counts.

The finale is a hex colour map validator. Build the allowed characters from a 0-9 range wrapped in template literals plus `a` to `f` in both cases, compute a string's length with a recursive type, then check each character. Each validator returns the string itself or `never`, so intersecting them reads like a sentence: the result is the string if every check passed, `never` otherwise. Add a hash prefix, infer the object through a helper function that just returns its argument, and an invalid hex value becomes a compile error.

## Who should watch

Library authors and developers who design typed APIs and want concrete patterns, not theory. His blog has longer write-ups of each one.

## Related Conf42 talks

- [JSDocs: It's like TypeScript but without all that TypeScript](https://www.conf42.com/JavaScript_2022_Austin_Gil_jsdocs_typescript) by Austin Gil at Conf42 JavaScript 2022, the gentle end of the type-safety spectrum.
- [TypeScript's Strict Compiler Options](https://www.conf42.com/JavaScript_2021_Daniel_Danielecki_TypeScripts_Strict_Compiler) by Daniel Danielecki at Conf42 JavaScript 2021.
- [Web applications of the future with TypeScript and GraphQL](https://www.conf42.com/JavaScript_2022_Roy_Derks_web_apps_future_typescript_graphql) by Roy Derks at Conf42 JavaScript 2022.

[Watch the talk on YouTube](https://youtu.be/V9GkqlyoeGs).

## Watch the talk

[Safer TypeScript](https://www.conf42.com/JavaScript_2022_Serhii_Bilyk_safer_typescript) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
