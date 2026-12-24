# TypeScript's red squiggles, no build step: the JSDoc route in four stages

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/jsdoc-typescript-checking-without-build-step

In short: Austin Gil (Akamai Technologies) at Conf42 JavaScript 2022 on adopting TypeScript type checking incrementally in plain JavaScript with JSDoc

You can get most of what TypeScript gives you without writing a line of TypeScript or adding a build step. At Conf42 JavaScript 2022, [Austin Gil](https://www.conf42.com/JavaScript_2022_Austin_Gil_jsdocs_typescript), Senior Developer Advocate at Akamai Technologies, laid out the path he follows on his own projects: JSDoc comments in plain JavaScript, checked by the TypeScript engine, adopted one file at a time and ending in CI checks and published type definitions.

It's aimed at people who haven't tried TypeScript, tried it and didn't like it, or are curious. If you already love TypeScript, Gil says up front that this may not be for you. His dog Nugget appears throughout, partly, he admits, to win the dog more Instagram followers.

## What's wrong with just using TypeScript?

Nothing, mostly. Gil likes what strong types bring: red squiggles for typos and type mismatches, safer refactors, IntelliSense that teaches you an API, faster onboarding, CI that blocks type errors from reaching production, easier maintenance of code you haven't touched in six months, and generated docs.

What he doesn't like is the tooling. JavaScript runs anywhere you paste it, in the browser, on the server, on embedded devices, even in space for NASA. TypeScript needs a transpilation step, has a learning curve for junior developers who likely know JavaScript better, and adds noise to the code. So he takes the best of both.

## Stage one: check a single file

The starting point is VS Code, which already runs the TypeScript language engine behind IntelliSense. That engine won't flag passing the number 2 to a `yell` function that expects a string, until you add a `// @ts-check` comment at the top of the file. Then the red squiggles appear, including for reassigning a string property to a number.

JSDoc tells the checker what you meant. A `@type` comment above a variable can allow a string or a number; a function doc block with `@param` and `@returns` makes `yell` reject numbers. It's all comments, so the code still runs anywhere. For complex objects, `@typedef` defines a type, such as a dog with a string breed, numeric age and optional name, and types can be imported from other files or from a `.d.ts` file.

## Stage two: check the whole project

Adding the comment to every file gets tedious. You can tick the implicit-project-config check-JS setting in VS Code for yourself, or, his preference for teams, add a `tsconfig.json` with `checkJs` set to true in the compiler options.

## Stage three: fail the pipeline on type errors

This is where you first need to install anything. A CI runner has no TypeScript engine, so you add the `typescript` package as a dev dependency, a `ts` script in `package.json`, and in `tsconfig.json` the files to check plus `allowJs` and `noEmit`, since there's no TypeScript to compile into JavaScript. Running the script reports each error by file, line and column, and as a required pipeline step it stops a type error before deploy.

## Stage four: ship types for your library

For library authors, flip `noEmit` off and turn on `declaration` and `emitDeclarationOnly`, with an output folder for the definitions, then point the `types` field in `package.json` at that folder. Consumers get types; you never wrote TypeScript.

## Do you have to choose?

No, and that's his main point. "I like this approach because you can do it incrementally and you don't have to rewrite your whole code base all at once," Austin Gil said at Conf42 JavaScript 2022. You can mix the two and move to TypeScript syntax later. He finds JSDoc better for describing objects and methods, while TypeScript is far better at typecasting, and the TypeScript team won't support every JSDoc feature. He's had no trouble on large JavaScript projects either way, though neither catches every bug, and both can eat hours that add nothing for the user. He writes the process up on his blog as TypeScript the easy way.

## Who should watch

JavaScript developers and library authors who want type safety without a compile step, and team leads looking for a low-friction way to introduce types.

## Related Conf42 talks

- [Safer TypeScript](https://www.conf42.com/JavaScript_2022_Serhii_Bilyk_safer_typescript) by Serhii Bilyk at Conf42 JavaScript 2022, for the opposite end of the spectrum.
- [TypeScript's Strict Compiler Options](https://www.conf42.com/JavaScript_2021_Daniel_Danielecki_TypeScripts_Strict_Compiler) by Daniel Danielecki at Conf42 JavaScript 2021.
- [How typescript improves Developer Experience](https://www.conf42.com/JavaScript_2024_Kacper_Szewczyk_31_typescript_developerexperience_improvement) by Kacper Szewczyk at Conf42 JavaScript 2024.

[Watch the talk on YouTube](https://youtu.be/o8sQOJ5wHQs).

## Watch the talk

[JSDocs: It's like TypeScript but without all that TypeScript](https://www.conf42.com/JavaScript_2022_Austin_Gil_jsdocs_typescript) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
