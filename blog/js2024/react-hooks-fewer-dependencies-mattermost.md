# Most React hook fixes are about having fewer dependencies

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/react-hooks-fewer-dependencies-mattermost

In short: Daniel Espino Garcia (Mattermost) at Conf42 JavaScript 2024 on React hooks - what useCallback costs, when to memo, and when useState is the wrong tool

Plenty of `useCallback`s in real React codebases are protecting a function that never needed to live inside the component. That's one of the habits Daniel Espino Garcia, Software Design Engineer at Mattermost, goes after at Conf42 JavaScript 2024. His talk opens up how hooks work inside React, argues that their overhead is rarely your bottleneck, and then gives a set of concrete rewrites whose common thread is fewer, clearer dependencies.

The examples come from real life: Mattermost, the open source alternative to Slack and Microsoft Teams, has a mobile app written entirely in functional components and a web app migrating to them, and it takes outside contributions. He has seen a lot of hooks, "some of them pretty smart uses some of them not so much."

## What is a hook, under the hood?

"Hooks are the future, or at least they are since 2019 when React added them," Daniel Espino Garcia said at Conf42 JavaScript 2024. In `ReactFiberHooks.js`, each hook is an object with a `memoizedState` and a `next` pointer to the following hook: a linked list. That's the whole reason for the rule against calling hooks conditionally. Change the call order and the list no longer lines up.

He walks through `useCallback`'s two halves. `mountCallback` stores the callback and its dependencies on first render; `updateCallback` compares the new dependencies with the stored ones and returns the old callback if they match. Yes, that costs memory, a dependency-comparison loop and some garbage collector stress. No, it probably doesn't matter: by Amdahl's Law, speeding up a part of the run only saves you that part's time, and your bottleneck is almost certainly not too many `useCallback`s. Readability comes first, because the code is written once and read many times.

## Move things out of the component

The cheapest dependency is the one you don't have. A constant or a callback that doesn't touch props or state belongs at module scope:

- It never changes between renders, so nothing needs to list it as a dependency.
- It isn't recreated each render, so less garbage collection.
- Nobody can quietly make it depend on something tomorrow.

The same principle covers what goes in the array. If an effect calls `handleAndroidKeyboard`, which calls `blur`, depend on `handleAndroidKeyboard` (wrapped in `useCallback` with `[blur]`), not on `blur` directly. List what the function actually uses, so the next person doesn't delete a dependency that looks unused.

## When is useState the wrong tool?

This section is the most useful. His rules:

- **Intermediate variables over raw props.** Compute `canPost = !isArchived && hasPermissions` and depend on `canPost`. One clearer name, one dependency, and the callback only changes when the result changes.
- **Lazy initialisers.** `useState(() => getOptionFromValue(options, defaultValue))` runs the loop over options once, not on every render.
- **Refs for values that don't affect rendering.** An infinite scroll's page counter is never displayed, so it goes in `useRef`, not state.
- **Functional updates.** `setElements(prev => [...prev, ...newElements])` drops `elements` from the dependency array and the re-renders that came with it.
- **The effect smell.** `setState` inside a `useEffect` with no `await` before it means the component renders twice for nothing. An aspect ratio computed from `width` and `height` is just `const aspectRatio = width / height`.

His summary: state for values that affect rendering and must persist independently of props; refs for component references and values that don't affect rendering; plain computed values for everything derivable from props and state.

## What should you memoize?

Only reference types. Memoizing a string buys nothing, since strings compare equal between renders anyway. Memoizing an object you immediately spread into props is equally pointless. `useMemo` is for objects and lists passed as props or used as dependencies, and for genuinely heavy calculations. `useCallback` is for functions passed as props or used as dependencies, not for a function you call during render to compute a prop's value.

## Custom hooks should be stable

Repeated boilerplate, like registering a navigation listener that checks for the back button, calls a callback and removes itself, becomes `useBackNavigation(onPressClose)`. Less repetition, one place to fix it. The catch: a custom hook that returns a new function on every call is a trap for its callers. Wrap the return value in `useCallback` so the same inputs give the same output, which is what anyone using a hook expects.

## Who should watch

React developers past the basics who want rules they can apply in code review tomorrow, and anyone tired of arguing about whether to wrap everything in `useCallback`. Short, code-heavy and opinionated in the right places.

## Related Conf42 talks

- Courtney Yatteau on [React and the art of gamification](https://www.conf42.com/JavaScript_2024_Courtney_Yatteau_15_react_gamification_frontend) at Conf42 JavaScript 2024.
- Daniel Espino Garcia's earlier talk on [how the magic of open source helps his project](https://www.conf42.com/JavaScript_2023_Daniel_Espino_Garcia_magic_oss_project) at Conf42 JavaScript 2023.
- Tejas Kumar on [React Server Components](https://www.conf42.com/JavaScript_2023_Tejas_Kumar_react_server_components) at Conf42 JavaScript 2023.

[Watch Daniel Espino Garcia's talk](https://www.conf42.com/JavaScript_2024_Daniel_Espino_Garcia_18_reacthooks_improvement_development)

[Watch the talk on YouTube](https://youtu.be/Hm1QM485u2s).

## Watch the talk

[Level up your react hooks](https://www.conf42.com/JavaScript_2024_Daniel_Espino_Garcia_18_reacthooks_improvement_development) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
