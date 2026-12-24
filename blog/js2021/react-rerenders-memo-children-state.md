# Your React app is slow because of your re-renders, not React

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/react-rerenders-memo-children-state

In short: Assaf Krintza (Livecycle) at Conf42 JavaScript 2021 on cutting React reconciliation work with production builds, React.memo, children props and local state

A demo running at 11.4 frames per second, then noticeably smoother once served as a production build, without changing a line of code: that is how Assaf Krintza, co-founder of Livecycle, opens the practical half of his Conf42 JavaScript 2021 talk, [React is Killing your Performance and it's Your Fault](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance). The title is the thesis. React's reconciliation is efficient but not free, and most slow components are slow because of how we trigger it.

## Declarative comes with a runtime bill

React lets you describe the UI instead of calling document.createElement and friends. To keep that promise, every prop or state change triggers a render that builds a new element tree, diffs it against the previous one, and turns the difference into the minimum DOM calls. The diff is fast, but it runs on every update, so the cheapest re-render is the one that never happens.

Before any of the tricks, his ground rules. Krintza said at Conf42 JavaScript 2021: "Optimize only when needed, because most of the times those optimizations, they don't matter unless they do." Premature memoisation adds bugs and complexity and can even slow things down. In his experience the most expensive work in a frontend is usually DOM changes rather than React itself, so rule those out first, and use the React DevTools extension to investigate.

## Check you are not benchmarking the dev server

The first demo draws random coloured circles every frame. Under the Create React App dev server, Chrome's FPS meter shows 11.4. Serve the same app as a production build from a plain HTTP server and the frame rate goes up by somewhere between 50% and 100%. The dev server does a lot of work for warnings and tooling. He admits this is the one he always forgets.

## React.memo, and how it bites

A pure component (same props and state, same output) can be wrapped in React.memo so React skips the render when the props have not changed. His demo is a draggable wrapper around an artificially slow child. Dragging updates the wrapper around 60 times a second, and without memo the slow child re-renders every time even though its text prop never changes. Wrap it, and dragging is smooth.

Two catches:

- **The comparison is shallow.** Props are compared by reference, so mutating an object prop (a size object with height and width, in his example) while using memo produces a UI that never updates. Create a new object with the spread operator instead.
- **Children are always new.** A component that takes children gets new element objects on every render, so memo always fails its comparison and only adds the cost of checking.

## Decouple the child, push state down

Two refactors often beat memo. First, pass the slow component in as children instead of rendering it inside the draggable. The draggable becomes a generic component, and since the child element is created by the parent, dragging no longer re-renders it.

Second, do not keep state higher than it needs to be. His last demo has a button that sets a random text colour, with that colour state living in a parent that also renders the slow component, so every click re-renders both. Moving the colour state into its own small component means the click only re-renders that component.

His summary fits on a sticky note: use the production build before optimising, use React.memo where props are stable, decouple children from their wrappers, and keep state as low as possible.

## Who should watch

React developers who reach for a library or a memo for every problem, and anyone whose app has one sluggish interaction they cannot explain. The demos are small and easy to reproduce at home. The talk predates React 18, but the reconciliation basics it explains still apply.

## Related Conf42 talks

- Travis WaithMair's [intro to Solid.js for React developers](https://www.conf42.com/JavaScript_2022_Travis_WaithMair_solidjs_react) at Conf42 JavaScript 2022, a framework built to avoid re-renders altogether.
- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.
- Daniel Espino Garcia on [levelling up your React hooks](https://www.conf42.com/JavaScript_2024_Daniel_Espino_Garcia_18_reacthooks_improvement_development) at Conf42 JavaScript 2024.

[Watch Assaf Krintza's talk](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance)

[Watch the talk on YouTube](https://youtu.be/QJb4s6GjvZs).

## Watch the talk

[React is Killing your Performance and it's Your Fault](https://www.conf42.com/JavaScript_2021_Assaf_Krintza_React_Performance) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
