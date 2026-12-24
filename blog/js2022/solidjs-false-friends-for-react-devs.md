# Solid.js looks like React, and that's the trap

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/solidjs-false-friends-for-react-devs

In short: Travis Waith-Mair (Plex) at Conf42 JavaScript 2022 on Solid.js for React developers - signals, memos, effects, and the habits that break reactivity.

Solid.js reads like React and runs nothing like it. At Conf42 JavaScript 2022, Travis Waith-Mair, Senior Software Engineer at Plex and author of the Bedrock Layout primitives library (written for React, ported to Solid), gives React developers a fast tour of Solid's fine-grained reactivity and, more usefully, the React habits that silently break it.

His framing is a language-learner's one. Spanish has false friends: universidad is university, presidente is president, and embarazada is very much not embarrassed (it means pregnant). Solid has false friends for React developers, and familiarity is exactly what gets you in trouble.

## Same JSX, different engine

Solid uses JSX, components and props. A simple component can be valid in either framework, and `createSignal` looks a lot like `useState`. But Travis is clear that Solid is not a drop-in replacement the way Preact is: you can't swap the import and go.

The difference is under the hood. React's virtual DOM flags a component whose state changed, re-renders, and touches the real DOM only at commit time. Solid has no virtual DOM. It is a compiled framework, and at compile time it wires its reactive primitives so that only the parts of the page that depend on a changed value get updated. As Travis Waith-Mair said at Conf42 JavaScript 2022, "Your component only renders once and then it never renders again."

## Three primitives, no dependency arrays

Everything in Solid breaks down into a signal, a memo or an effect:

- **Signal**: `createSignal(0)` gives you a getter and a setter. The value is a function call, `count()`.
- **Effect**: `createEffect` reruns when the signals it reads change. His example sets `document.title` from the count. No dependency array, because Solid already knows what the effect reads.
- **Memo**: `createMemo` is effect plus signal - it reruns only when its inputs change and returns a signal. Good for expensive calculations.

In the counter demo, clicking the button doesn't rerun the `Counter` function. The effect reruns, the paragraph showing the count updates, and nothing else is touched.

Because components run once, the rules of hooks don't apply. You can create an effect inside an `if`. You can lift a signal out of the component to module scope and import it into two components, and both stay in sync: a common way to do simple global state, with more sophisticated stores in the docs for bigger cases.

## The false friends

**Don't return early.** In React, a loading guard that returns before the main JSX is normal. In Solid, the component never reruns, so when the data arrives, the rest of the component never happens. Use control-flow components instead: `<Show>` with a `fallback`, plus `Switch`, `For`, error boundaries and `Suspense`.

**Don't compute outside JSX or primitives.** Deriving a double count as a plain constant from `count()` captures the value once and loses reactivity. Wrap it in a function, or put the expression right in the JSX.

**Don't destructure props.** This is the one that catches nearly every React developer. A reactive prop is compiled into a getter that calls the signal, so destructuring in the signature (or right after) reads it once and freezes it. Treat every prop as if it were a signal: use `props.name` in the JSX. When you need to split or merge props, `splitProps` and `mergeProps` do it safely.

**Forget useRef and useCallback.** No rerenders means no need to keep identities stable. Assign a ref to a plain `let`, focus it in `onMount`, and pass functions directly.

If that's too much to remember, there's `eslint-plugin-solid`, the equivalent of React's hooks lint rules.

## Why bother?

React has the market share. Travis's case for Solid: the highest satisfaction rating in the State of JS 2021 results, in its first year on the list; performance by default from creator Ryan Carniato, without making developer experience pay for it; and an ecosystem with routers, UI components, tooling and starters. SolidStart, a meta-framework in the same spirit as Remix or Next, was in beta at the time.

## Who should watch

React developers curious about signals, or about to touch a Solid codebase. It's a short intro with real code, and the gotchas section alone will save you an afternoon of wondering why your loading spinner never goes away. Next stops he recommends: the solidjs.com tutorial, the playground, and the Solid Discord.

## Related Conf42 talks

- Li Hau Tan on [building your own Svelte](https://www.conf42.com/JavaScript_2022_Li_Hau_Tan_svelte), from the same event - another compiler-first take on reactivity.
- Assaf Krintza on [why React is killing your performance](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance) at Conf42 JavaScript 2021, which pairs nicely with the virtual DOM half of this talk.
- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.

[Watch Travis Waith-Mair's talk](https://www.conf42.com/JavaScript_2022_Travis_WaithMair_solidjs_react)

[Watch the talk on YouTube](https://youtu.be/cEbEYSN8o1U).

## Watch the talk

[Intro to Solid.js for React Developers (or anyone else)](https://www.conf42.com/JavaScript_2022_Travis_WaithMair_solidjs_react) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
