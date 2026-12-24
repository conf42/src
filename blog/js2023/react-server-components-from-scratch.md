# React Server Components send objects, not HTML, and here is the proof

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/react-server-components-from-scratch

In short: Tejas Kumar at Conf42 JavaScript 2023 on building React Server Components from scratch to show how they work

The most common thing people get wrong about React Server Components is what goes over the wire. At Conf42 JavaScript 2023, Tejas Kumar, a developer relations consultant, builds server components from scratch on Express and Vite, following Dan Abramov's RSC-from-scratch guide, to show that the server sends serialised React elements, then explains how to get a codebase ready for them.

Tejas Kumar said at Conf42 JavaScript 2023: "A lot of people say they send HTML to the client. They don't do that." The rest of the talk earns that line.

## React has always been an architecture

Kumar starts with history. React ten years ago meant JSX, view as a function of state, one-way flux data flow and a pile of hand-written webpack and Babel config. Today it is a Vite one-liner and the tooling is invisible. Server components, he argues, put us back in the some-assembly-required era: an architecture built on next-generation tooling that was still experimental and not production ready when he gave the talk, which brings the server in at every level of the tree. A single card or blog post can be a server component while its parent stays a client one, so bulky dependencies like a date formatter or a Markdown parser never ship to the browser.

## Building it, one error at a time

The demo app is a dog breed site with a rotating dog, a name field and full page reloads that wipe both. The build goes in steps, and each failure teaches something:

1. **Add a server.** Express, a dynamic import per path, renderToString of the layout. Now there is HTML, but with holes where the data should be.
2. **Make components async.** Delete the useState and useEffect plumbing and just await fetch inside the component. React crashes: objects are not valid as a React child, found a Promise.
3. **Turn JSX into a client object.** A recursive function handles null, strings, numbers, booleans and arrays; for objects it checks $$typeof against Symbol.for('react.element'). If the element's type is a string like div, it processes the props; if it is a function, it calls the component, awaits it and recurses into whatever it returned. The output is one big plain object tree. Render that to HTML on the server and the pages finally have data.
4. **Hydrate on the client.** Inline the tree into the page as a script so there is no extra network waterfall, then hydrate. It breaks worse, because symbols don't survive JSON.stringify. A replacer swaps the element symbol for a placeholder string on the server, and a reviver passed to JSON.parse swaps it back on the client.
5. **Client-side navigation.** Intercept link clicks, push history state, fetch the next page with a jsx=true query parameter that returns just the serialised tree, and call root.render with it. The typed name survives, the background colour fades instead of flashing, and the dog never stops spinning.

That is the whole mechanism: a JSX tree becomes an object, gets serialised, crosses the network and React picks it up on the other side. Kumar also widens the meaning of client: anything that consumes the server component output, including React on the server producing HTML.

## Should everything be a server component?

No. "Client components have their place, server components have their place," he says, and the job is to weave them together. His three tips for getting ready:

- **Fetch data early**, as high up as possible and before any state is set, ideally at the server level.
- **Move interaction boundaries down.** A card with a title, body and button is usually one file, but the onClick handler can't be serialised, so the button must be its own component. Keep interactive pieces in granular modules of their own.
- **Replace context with server-side cache.** React context is shared across clients on the server, so per-user data like preferences belongs in a cache namespaced by user.

He ends on the community itself, asking for kinder discourse after watching people like Dan Abramov burn out.

## Who should watch

React developers who use Next.js App Router and want to know what it is doing under the hood, and anyone who has nodded along to an RSC explanation without quite following it. It's a long one, mostly live coding; the from-scratch build is the payoff.

## Related Conf42 talks

- Assaf Krintza on [why React is killing your performance](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance) at Conf42 JavaScript 2021.
- Luciano Mammino on [a 0-cost invite-only website with Next.js and Airtable](https://www.conf42.com/JavaScript_2022_Luciano_Mammino_0cost_website_nextjs_airtable).
- Iniubong Obonguko on [server-side JavaScript with NitroJS](https://www.conf42.com/JavaScript_2024_Iniubong_Obonguko_27_serversidejavascript_nitrojs_supercharging) at Conf42 JavaScript 2024.

[Watch Tejas Kumar's talk](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components)

[Watch the talk on YouTube](https://youtu.be/0fHQl40fdcg).

## Watch the talk

[React Server Components: A Deep Dive](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
