# Promises run too early and type errors as any. fp-ts fixes both

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/lazy-typed-alternatives-to-promises

In short: Naty Rocha (Stack Builders) at Conf42 JavaScript 2022 on lazy, typed alternatives to promises - fp-ts Task, TaskEither, RemoteData and Fluture.

A JavaScript promise starts running the moment you create it, its errors are typed as `any`, and nothing stops you from leaving off the `.catch()`. At Conf42 JavaScript 2022, Naty Rocha, Software Developer at Stack Builders in Quito, Ecuador, walks through a React demo that pits promises against the functional alternatives in fp-ts (Task, TaskEither, RemoteData) and the Fluture library, one downside at a time.

It is not an anti-promise rant. She credits promises with killing callback hell, being declarative, and having railway-oriented control flow, where a failure switches the computation from the success rail to the error rail. Her slides list the downsides she then demonstrates: eager evaluation, error types, unchecked exceptions, poor referential transparency, and nesting that gets complicated.

## Why does laziness matter?

In fp-ts, a Task is the lazy cousin of a promise. As Naty Rocha said at Conf42 JavaScript 2022, "A task is basically a promise that can never fail," and its main benefit is that it runs only when you call it. Her demo assigns a fetch promise to a constant, saves the file, and the request fires on page load anyway. The equivalent Task sits there until a button click (or a `useEffect`) runs it. Remove the thunk that wraps it and the type checker complains that a Task can't be a promise.

Laziness pays off in composition. With fp-ts `pipe`, she maps and filters a not-yet-run Task of GitHub repositories, keeping only the JavaScript ones and then just their names, and calls the Task at the very end of the pipe. With a promise you have to wait for the data before you can start shaping it.

## Refactoring that doesn't change behaviour

Referential transparency is the subtle one. She builds an array of two promises and gets both results. Then she does the obvious refactor - extract the promise into a function and reuse it - and gets only the first result back, because the promise already ran. Do the same refactor with Tasks and you get both results, as you would expect. A refactor that changes the output is exactly what the functional crowd means by a lack of referential transparency, and it's a neat ten-second demo of why they care.

Short-circuiting tells the same story. `Promise.all` over several delayed promises plus one rejection reports the failure but still evaluates the rest. A sequenced array of Tasks stops at the first failure and never runs the remaining ones. You can also traverse, or run Tasks in parallel, when that's what you want.

## TaskEither makes the error part of the type

TaskEither is a Task that can fail, with the result typed as Left for errors and Right for success. A promise's `.catch` hands you an `any`. A TaskEither declares the error type and the success type (an array of GitHub repositories in her demo), and you can't map over it directly: you fold it, giving one function for the Left and one for the Right, each returning a React node. Try to return something that isn't the declared error type and the compiler stops you. With promises, the loading, error and success states are yours to track by hand.

RemoteData, from the fp-ts-compatible remote-data-ts library, goes one step further and splits a request into four states: initial, pending, failure and success. Fold it and the compiler makes you handle all four. Her demo throttles the network so you can watch it move from not called to loading to success, then breaks the URL to get the failure branch.

## Futures you can cancel

Fluture's Future has the same laziness and composability, plus cancellation. Running a Future with `fork` returns a cancel function. Her example waits three seconds before resolving, with a cancel handler that clears the timeout. Click cancel and the Future never resolves. She points to reactive UIs like React or Vue, where a user clicks away from the thing that started a request.

## The honest caveats

Her conclusions are balanced. The learning curve is steep. Documentation for these libraries can be hard to understand, though the types do a lot of explaining. And use them with caution: dropping them everywhere without good practice is overkill. Learn the functional basics first. Next stops on her list: Effect-TS, RxJS, algebraic data types, and io-ts for validation.

## Who should watch

TypeScript developers tired of `any` in their catch blocks, and React developers juggling isLoading flags. If you've never seen fp-ts, the demo-driven format makes it far less intimidating than the docs.

## Related Conf42 talks

- Serhii Bilyk on [safer TypeScript](https://www.conf42.com/JavaScript_2022_Serhii_Bilyk_safer_typescript), from the same event.
- Jordane Grenat with [Highway to Elm](https://www.conf42.com/JavaScript_2021_Jordane_Grenat_Elm_frontend), on the functional frontend language, at Conf42 JavaScript 2021.
- Daniel Danielecki on [TypeScript's strict compiler](https://www.conf42.com/JavaScript_2021_Daniel_Danielecki_TypeScripts_Strict_Compiler) at Conf42 JavaScript 2021.

[Watch Naty Rocha's talk](https://www.conf42.com/JavaScript_2022_Naty_Rocha_promises_our_only_choice)

[Watch the talk on YouTube](https://youtu.be/PksLCI5olw8).

## Watch the talk

[Are promises our only choice?](https://www.conf42.com/JavaScript_2022_Naty_Rocha_promises_our_only_choice) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
