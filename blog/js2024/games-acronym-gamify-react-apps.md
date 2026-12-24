# GAMES, a five-letter checklist for gamifying a React app

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/js2024/games-acronym-gamify-react-apps

In short: Courtney Yatteau (Esri) at Conf42 JavaScript 2024 on gamifying React apps with XP bars, Context API, memoization, Suspense and social sharing

Gamification is half psychology and half plumbing, and Courtney Yatteau's talk at Conf42 JavaScript 2024 is honest about the plumbing. The Developer Advocate at Esri, a former high school maths and computer science teacher, packs her approach into an acronym, GAMES, then builds a small gamified map app in React that picks up one letter at a time: an XP bar, a context-backed store, memoization, lazy loading and a Share on X button.

The pitch is that React's component model suits this kind of feature well: progress bars, badges and leaderboards are reusable interactive components, and the hard part is keeping state and rendering sane as you add more of them.

## What does GAMES stand for?

- **G, Gamified components**: XP points, badges, progress bars, weekly targets. Her example is Codecademy, which combines all four.
- **A, Advanced state control**: React's Context API for state many components need. She cites Headspace managing UI theming through a context provider.
- **M, Memoization**, which evolves into modern optimization: `React.memo` and `useMemo` to skip re-renders, with the React Compiler (in beta at the time) set to automate most of it. Grammarly's suggestions panel is her example of a memoized component that re-renders only when the typed input changes.
- **E, Efficient rendering**: `React.lazy` and Suspense, so heavy components and animations load when needed. Duolingo's character animations are the case study.
- **S, Social interaction**: leaderboards, following friends, sharing milestones. Duolingo again.

Starbucks gets the full five-letter treatment: a stars progress bar, bonus challenges for visiting several days in a row, Context for locale and currency, memoized prices and formats, and gift cards for the social part. Treat the architecture claims about other companies' apps as her reading of them; for Starbucks she says the app likely uses lazy loading and Suspense, rather than claiming it.

## Why is gamification more than badges?

Her framing: "It's really about how we create these applications to make users want to come back for more," Courtney Yatteau said at Conf42 JavaScript 2024. The apps people can't put down take routine or hard tasks (ordering coffee, learning a language, managing anxiety) and attach achievement to them. The teacher background shows here: she has watched it work on students before writing it in React.

## The demo: XP on a map of Washington, D.C.

The live-coding half starts with a Vite project and a map component that renders Washington, D.C. through Esri Leaflet and the ArcGIS community basemap, with the API key read from `import.meta.env`. A `useRef` holds the map instance so it initialises once, not on every render, and she drops in the classic reminder that Leaflet wants latitude first while other mapping libraries want longitude first.

Then the letters:

1. **G**: a `ProgressBar` component takes the current XP, fills to a max of 100 and resets on level-up. A Gain XP button adds 10 per click. She suggests the real version should award XP for places the user discovers on the map.
2. **A**: the local `useState` moves into a `GameContext` with `useReducer`, handling an increment-XP action (payload 10) and a reset-XP action, and a `GameProvider` wraps the app in `main.jsx`.
3. **M**: the progress bar gets wrapped in `React.memo` so it re-renders only when XP changes. She admits it barely matters in an app this size and matters a lot once leaderboards and multiplayer arrive.
4. **E**: the progress bar is loaded with `React.lazy` inside a Suspense boundary with a loading fallback, to show the mechanics of code splitting.
5. **S**: a `SocialShare` component builds a pre-filled X post with the user's XP and opens it in a new window.

The starter and final code are at [github.com/cyatteau/gamified-demo-conf42js-2024](https://github.com/cyatteau/gamified-demo-conf42js-2024).

## Who should watch

React developers who've been asked to make a product stickier and want a structure for it, and anyone who wants a gentle, working example of Context plus `useReducer`, `React.memo` and Suspense in one small app. Seasoned React engineers will know the hooks; the value is in how they map onto game mechanics.

## Related Conf42 talks

- Daniel Espino Garcia on [levelling up your React hooks](https://www.conf42.com/JavaScript_2024_Daniel_Espino_Garcia_18_reacthooks_improvement_development) at Conf42 JavaScript 2024.
- Abhinav Chunchu on [adaptive interfaces and data-driven UX](https://www.conf42.com/JavaScript_2024_Abhinav_Chunchu_2_adaptiveinterfaces_datadrivenux) at Conf42 JavaScript 2024.
- Andrey Makarov on [building a Battleship game](https://www.conf42.com/JavaScript_2023_Andrey_Makarov_battleship_game) at Conf42 JavaScript 2023.

[Watch Courtney Yatteau's talk](https://www.conf42.com/JavaScript_2024_Courtney_Yatteau_15_react_gamification_frontend)

[Watch the talk on YouTube](https://youtu.be/7WICBITeuc4).

## Watch the talk

[React and the Art of Gamification](https://www.conf42.com/JavaScript_2024_Courtney_Yatteau_15_react_gamification_frontend) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
