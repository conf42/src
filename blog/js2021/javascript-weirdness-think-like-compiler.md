# JavaScript's weird parts stop being weird when you think like the compiler

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/javascript-weirdness-think-like-compiler

In short: Rob Richardson (Cyral) at Conf42 JavaScript 2021 on hoisting, scope, this, the event loop and async/await, explained through how the engine runs code

Most of JavaScript's famous weirdness is the engine doing exactly what it was designed to do. At Conf42 JavaScript 2021, Rob Richardson, Developer Advocate at Cyral, walks through hoisting, var versus let versus const, the meaning of this, the event loop and async/await with one habit: pause, think like the compiler, and predict the output before the answer appears.

It's a quiz-style talk. Each snippet is followed by a let's-think-like-the-compiler walkthrough and his refrain, is that what you got? Rob credits Jonathan Mills' talk on JavaScript's scary side as the starting point.

## Why is JavaScript like this?

Brendan Eich wrote it in ten days about 25 years before the talk, and the engines (V8, SpiderMonkey, Chakra, JavaScriptCore) copied it with remarkable fidelity, bugs included. Rob points out that the early cross-browser pain was mostly the DOM, not the language. And JavaScript ships as source code, running on a machine the developer has long left, so its instinct is to keep going. Hence automatic semicolon insertion: semicolons are required, Rob says, "the engine does require it. It's just really good at putting them in place if you don't."

He warms up with the classics from the Wat video: undefined used to be an ordinary variable you could assign to, typeof null is object, and typeof NaN is number.

## Why does hoisting work?

The engine works in two phases: the first pass allocates every variable it finds, the second runs the code. Use a var before its declaration line and you get undefined, not an error, because the slot already exists. Hoisting is the story we tell to explain that. Rob calls it a convenient lie: once you picture the two passes, you don't need it.

From there he runs a set of variations on one foo variable, declared inside or outside a function, inside curly braces or not, or never declared at all. The undeclared case is the trap. Assigning to a variable that doesn't exist quietly creates a global; reading one that doesn't exist throws a ReferenceError. "Javascript tries to correct whenever it can, and it can create new variables," Rob Richardson said at Conf42 JavaScript 2021, but it can't make up a value to read. Two developers who both forget to declare i will overwrite each other's loop counter.

## What changes with let and const?

They are scoped to curly braces, which feels natural if you come from C#, Java or C++. Forget the declaration and a let example still leaks a global; declare it properly and you get the ReferenceError you wanted. const stops you reassigning the binding (the object it points to can still change). His practical warning: if Babel was compiling your const down to var, reassignments never failed. Change the build to target modern JavaScript and a batch of TypeErrors appears. Babel didn't break anything; the bugs were always there.

## What is this, really?

His one-line definition: "This is the thing to the left of the dot." Call a method through the object and this is the object; copy the method into a variable and this becomes the global object; put it in an event listener and this is the button. Wrap it in setTimeout and you lose the context, because the callback runs as a plain function call. Then the tools: call sets this and runs the function right away, bind returns a new function with this fixed, and arrow functions capture this where they are defined. That's why a find-and-replace from function to arrow functions can break an app, and why binding an arrow function again does nothing: this is already fixed.

## How does the event loop explain setTimeout of zero?

Using an online event loop visualiser, he shows the call stack, the callback queue and the web APIs waiting on outside events. Nothing in the queue runs until the stack is empty, which is why a loop scheduling ten timeouts logs ten, ten times. On a Node server, one request counting to a million or processing an image blocks every other request. A setTimeout of zero or process.nextTick isn't pointless: it gives the thread back so others can run.

## Do you need a big-bang rewrite to adopt async/await?

No. He calls async/await "clearly stolen. I mean inspired by" C#, and in JavaScript it sits on promises and generators, so the two mix freely: call an async function without awaiting and you get a promise you can chain then on, and await any old promise-returning library. For parallel work, start the tasks without awaiting, then await Promise.all on the three promises: three one-second tasks finish in about a second, not three.

## Who should watch

Developers who know JavaScript by habit and want the mental model behind it, interview candidates who'll meet these puzzles, and anyone who has had an arrow-function refactor go wrong. Experienced engine people won't learn much new, but the predict-the-output format makes it a good talk to watch with a team.

## Related Conf42 talks

- Jordane Grenat on [Elm](https://www.conf42.com/JavaScript_2021_Jordane_Grenat_Elm_frontend), the same event's case for leaving JavaScript's oddities behind.
- Naty Rocha on [whether promises are our only choice](https://www.conf42.com/JavaScript_2022_Naty_Rocha_promises_our_only_choice) at Conf42 JavaScript 2022.
- Lorenzo Pieri on [the Node.js event loop](https://www.conf42.com/JavaScript_2023_Lorenzo_Pieri_nodejs_eventloop_fairytale) at Conf42 JavaScript 2023.

[Watch Rob Richardson's talk](https://www.conf42.com/JavaScript_2021_Rob_Richardson_Grumpy_Parts)

[Watch the talk on YouTube](https://youtu.be/ibNyKisDalM).

## Watch the talk

[JavaScript the Grumpy Parts](https://www.conf42.com/JavaScript_2021_Rob_Richardson_Grumpy_Parts) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
