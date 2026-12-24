# Write a Svelte compiler in 40 minutes, and finally get what compile means

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/build-your-own-svelte-compiler

In short: Li Hau Tan (Shopee) at Conf42 JavaScript 2022 on building a tiny Svelte compiler live, from parser to analysis to generated JavaScript

Everyone says Svelte is a compiler. Few people could write one. At Conf42 JavaScript 2022, [Li Hau Tan](https://www.conf42.com/JavaScript_2022_Li_Hau_Tan_svelte), a Svelte maintainer and engineer at Shopee in Singapore, live-coded a stripped-down Svelte compiler that turns a counter component into plain DOM instructions, and showed why the analysis step is what makes the output small.

It's in the spirit of build-your-own-React: no slides about Svelte's API, just a parser, an analyser and a code generator written in one sitting. If you have ever nodded along when someone says Svelte compiles the framework away, without knowing what that means, this fixes it.

## Why compile a UI framework at all?

Tan's path is a familiar one. jQuery let him find elements and change them by hand, which got messy as apps grew. React let him describe the view as a function of data and diff virtual DOM snapshots, but because React can't know in advance which elements or handlers you'll use, its runtime has to prepare for everything. For a small app the library can outweigh your code.

Svelte's pitch is to write declarative components but get the lean, direct DOM code you'd have written with jQuery. The component he compiles is the classic counter: a script block with a `counter` variable and increment and decrement functions, two buttons with click handlers, and a div showing the count.

## What does a compiler actually do?

"It takes your code, parse it, analyze it, and finally generate an output," Li Hau Tan said at Conf42 JavaScript 2022. Parsing produces an abstract syntax tree (abstract because it keeps meaning, not semicolons). Analysis walks the tree to find which variables are declared, used and changed. Generation uses the tree and the analysis to write optimised JavaScript.

Before writing any of it, he designs the output: a function returning an object with `create`, `update` and `destroy` methods. Create builds elements with `createElement` and `createTextNode`, attaches listeners and appends to the target; destroy removes listeners and children. Update takes the list of changed variables and refreshes only the text nodes that depend on them.

## How do you parse a template into a tree?

You start with a grammar. He shows Backus-Naur form on JSON first (an object is braces around a property list, a property list is a property or a property list plus a comma and a property), then writes one for his mini Svelte: fragments made of scripts, elements, expressions or text; elements with tag names, attribute lists and child fragments.

The parser is a pointer `i` into the source string and three helpers: `match` checks what's at `i`, `eat` matches and advances or throws a syntax error, and `readWhileMatching` consumes characters against a regex and returns them. Then there's one function per grammar rule, recursion doing the rest. JavaScript inside script tags and curly braces goes to Acorn, because nobody is writing a JS parser on stage.

## How does it know what changes?

Variable names aren't enough: a local `let counter` inside a function shadows the top-level one. Scopes are subtrees of the AST, and he uses the periscopic library to map scope-creating nodes to their scopes, then estree-walker to traverse depth-first, tracking the current scope on enter and leave. An `UpdateExpression` whose variable resolves to the root scope is a change. A second walk over the template marks variables used in attributes or expressions.

## Where does the small output come from?

Code generation pushes strings into create, update and destroy arrays per node type: elements, text, `on:click` attributes (strip the first three characters for the event name), and expressions, which become text nodes plus an update instruction only if the variable changes. For the script, he rewrites the AST to insert a `lifecycle.update(['counter'])` call after each change, but only for variables the template uses, then prints it back with escodegen.

The payoff demo: modify only a local variable and the update call disappears and the update method is empty. Remove the counter from the template and the code stops calling update at all, even though the variable still changes. That's the Svelte idea in miniature: generate only the code the component needs.

## Who should watch

Front-end developers who use Svelte, Solid or any compiled framework and want to understand the machinery, and anyone curious about writing a parser. He continues the series, including reactive declarations and server-side rendering, in a Build your own Svelte playlist on his YouTube channel.

## Related Conf42 talks

- [Intro to Solid.js for React Developers (or anyone else)](https://www.conf42.com/JavaScript_2022_Travis_WaithMair_solidjs_react) by Travis Waith-Mair at Conf42 JavaScript 2022.
- [React is Killing your Performance and it's Your Fault](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance) by Assaf Krintza at Conf42 JavaScript 2021.
- [Highway to Elm, a safer and funnier front-end world!](https://www.conf42.com/JavaScript_2021_Jordane_Grenat_Elm_frontend) by Jordane Grenat at Conf42 JavaScript 2021, another compiled take on the front end.

[Watch the talk on YouTube](https://youtu.be/E5JMyl8r3zc).

## Watch the talk

[Build your own Svelte](https://www.conf42.com/JavaScript_2022_Li_Hau_Tan_svelte) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
