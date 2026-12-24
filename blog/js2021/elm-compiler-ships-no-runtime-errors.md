# Elm's pitch for the front end - if it compiles, it works

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/elm-compiler-ships-no-runtime-errors

In short: Jordane Grenat (Viseo) at Conf42 JavaScript 2021 on Elm, a typed functional language for web apps that rules out null crashes at compile time

JavaScript can never take a mistake back, and Elm can. That's the core of Jordane Grenat's case at Conf42 JavaScript 2021: Jordane, a web software engineer at Viseo, argues that Elm, a statically typed functional language built only for web applications, trades JavaScript's eternal backward compatibility for a compiler that refuses to ship whole classes of bugs, null crashes first among them.

The talk is half argument, half live coding: a tour of the syntax in the Elm REPL, then a small heads-or-tails game built step by step in the editor.

## What's wrong with JavaScript, in his framing?

Backward compatibility is both the web's best feature and its curse. Because nothing can be removed, the oddities stay forever. His opening example: in JavaScript, null greater than zero is false, null equal to zero is false, yet null greater than or equal to zero is true. The language only grows, and you end up learning callbacks, promises, generators and async/await, then which one to use when, then a framework, then a bundler.

The dynamic nature also hurts tooling: editors can only help so far, dead code elimination is guesswork inside a module, and the feedback loop often runs through the browser. And npm packages can do almost anything once installed. But his main complaint is confidence. "I will even bet my house that the majority of bugs in JavaScript are caused by null pointer exception," Jordane Grenat said at Conf42 JavaScript 2021.

## How does Elm get rid of null?

It doesn't have one. Elm has Maybe, a custom type that is either Nothing or Just a value, and because the type says a value can be missing, the compiler forces you to handle that case. Jordane quotes Tony Hoare calling the null reference his billion-dollar mistake, then shows why Elm can't make it.

The same idea runs through custom types. His JavaScript example models a remote string with three variables (the value, an isLoading flag, an isError flag), which allows nonsense states like loading and errored at once. In Elm it becomes one type: not loaded, loading, loaded with a string, or error with a code and message. Impossible states simply can't be written down.

The numbers he cites come from NoRedInk, an e-learning platform and big Elm user: over three years, about 62,000 JavaScript runtime exceptions from roughly 17,000 lines of JavaScript, against almost zero from about 200,000 lines of Elm.

## Why does he call functional programming honest?

He skips the academic definition. A JavaScript sendEmail function might throw if the address is missing, and you won't know without reading the body. In Elm, side effects are declared in the types, so a function can't quietly call the network. "In elm you don't execute side effects, you let the runtime execute them," he said. The coin flip in his demo shows how: the update function returns a command, a recipe for a random coin, and the runtime runs it and sends the result back as a message.

That loop is the Elm Architecture: a model holding all state, a view function rendering it to HTML, messages from user events, and an update function returning the next model. If it reminds you of Redux, that's because Redux took it from Elm.

## The compiler as pair programmer

Much of the demo is the compiler talking back. Concatenating strings with plus gets an error that points at the exact spot and tells you to use the double-plus operator; a list mixing strings and numbers gets an error with a link explaining what to do instead. "In elm the errors will guide you to working code," he said, and the heads-or-tails game grows by adding a state, watching the compiler list every case you forgot, and fixing them.

Two details stood out. The package manager enforces semantic versioning: the compiler works out whether your change is a patch, minor or major release, so an update can't silently break your app. And publishing a package requires documentation.

## Where does Elm hurt?

He's fair about the costs. Governance is essentially one person, the language's creator Evan Czaplicki, so you take his direction or leave it. Some find it verbose because everything is explicit. And talking to JavaScript is asynchronous message passing, which takes getting used to.

## Who should watch

Front-end developers tired of chasing undefined in production, teams with complex UI state and frequent refactoring, and anyone who wants a gentle on-ramp to typed functional programming. He adds that writing Elm made his JavaScript more readable, and points to his GitHub workshop for a hands-on start. React and Redux users will recognise more of it than they expect.

## Related Conf42 talks

- Daniel Danielecki on [TypeScript's strict compiler](https://www.conf42.com/JavaScript_2021_Daniel_Danielecki_TypeScripts_Strict_Compiler), the same safety argument from inside the JavaScript world.
- Sergii Zhuravel on [Redux tools for React-Redux apps](https://www.conf42.com/JavaScript_2021_Sergii_Zhuravel_Reduxtools_ReactRedux_apps), the architecture Elm inspired.
- Serhii Bilyk on [safer TypeScript](https://www.conf42.com/JavaScript_2022_Serhii_Bilyk_safer_typescript) at Conf42 JavaScript 2022.

[Watch Jordane Grenat's talk](https://www.conf42.com/JavaScript_2021_Jordane_Grenat_Elm_frontend)

[Watch the talk on YouTube](https://youtu.be/IiZMILEPOa0).

## Watch the talk

[Highway to Elm, a safer and funnier front-end world!](https://www.conf42.com/JavaScript_2021_Jordane_Grenat_Elm_frontend) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
