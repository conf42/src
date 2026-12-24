# Six ways to split a frontend monolith, from iframe to Module Federation

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/six-ways-to-split-a-frontend-monolith

In short: Aleksandr Guzenko (IT_ONE) at Conf42 JavaScript 2023 on when a frontend monolith stops paying off and which of six splitting methods fits

The iframe shipped in 1997 and it is still a legitimate way to split a frontend. At Conf42 JavaScript 2023, Aleksandr Guzenko, Tech Lead at IT_ONE, who leads development of a large banking application, lays out six ways to break a frontend monolith, from that old tag to Webpack 5 Module Federation, and closes with a plain table of when each one is the right call.

It is a compact talk, and a refreshingly unideological one: he starts by defending the monolith.

## Is the monolith actually the problem?

Guzenko frames it with the familiar cost-per-line curve. A monolith is cheap early, because everything lives in one place. Micro-architecture costs more up front, for the setup each independent piece needs, but its cost climbs slowly as the codebase grows. The monolith's cost curve bends sharply upward, because every change touches the whole system.

His conclusion is two sentences long: the monolith is not bad, and, as Aleksandr Guzenko said at Conf42 JavaScript 2023, "monolith is not bad until a certain point". Spotting that point is subjective, so he gives four triggers:

- Long builds and CI pipelines (his example: a pipeline that needs six hours).
- Rapidly increasing codebase complexity.
- A rising entry threshold, where only senior developers can be onboarded efficiently.
- More than five people on the project, which he admits is the softest one; he knows a 15-person monolith that works well.

## The six options, in order of age

**iframe.** The original frontend micro-service. Still the right answer for embedding a module, such as a map on a landing page, or composing a few simple apps, like an independent sidebar of links.

**Nginx or another proxy server.** Some pages are served as a separate bundle behind a proxy. He calls it the most controversial and non-obvious option: you reload the whole bundle on navigation, lose the single-page-app benefits and duplicate code. It earns its place during a framework migration, where old pages stay on the old app and new pages go to the new one until only one remains.

**Web Components.** Native component encapsulation of styles and logic, browser support and framework independence, so one component can live inside React, Angular or Vue apps. Why didn't it take over? Because people choose React and Angular for their APIs (hooks, context, decorators) and their ecosystems, not only for components. Good for a company-wide UI kit.

**npm packages.** The most common method and, in most cases, the best one. Split the app into packages first; you can turn those packages into micro-frontends later. The costs are real: debugging means rebuild, substitute and rerun the host just to see a console line, and releases go package-first, then version bump, then host deploy. The payoffs are easy implementation, versioning and faster pipelines, because the host no longer runs every package's tests.

**single-spa.** A container that registers applications, gives them lifecycle methods (load, mount, unmount) and maps URLs to apps. Pick it when you must combine apps written in different frameworks.

**Webpack 5 Module Federation.** Only on Webpack 5; on version 4 the plugin is not an option. Each app declares an entry point listing what it exports, which he likes as a public-API pattern, and shared libraries are cached so ten React apps don't load React ten times. Unlike single-spa, you can consume a single module from another app, say just its selectors, rather than the whole application.

## The decision table

His closing slides are the part to screenshot. Proxy server: you are mid-migration, don't want micro-frontends, and can sacrifice performance for a while. npm: you want a smaller codebase and don't want micro-frontends at all. single-spa: mixed frameworks, lifecycle control or URL-based routing between apps. Module Federation: you want to optimise the bundle and you are on Webpack 5.

## Who should watch

Frontend leads arguing about micro-frontends who need a shared vocabulary, and teams who suspect they need them but would be fine with a few npm packages. If you already run Module Federation in production, this is a refresher, not new ground.

## Related Conf42 talks

- Maksim Zemskov argues the other side in [scaling an application without microfrontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends), also at Conf42 JavaScript 2023.
- Tomasz Krajewski on [micro frontend foundations](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations) at Conf42 JavaScript 2021.
- Aleksandr Guzenko returned a year later with [preventing architectural debt with Feature-Sliced Design](https://www.conf42.com/JavaScript_2024_Aleksandr_Guzenko_3_architecturaldebt_featuresliceddesign_cleancode).

[Watch Aleksandr Guzenko's talk](https://www.conf42.com/JavaScript_2023_Aleksandr_Guzenko_breaking_monolith_code_splitting_techniques)

[Watch the talk on YouTube](https://youtu.be/kiL0mpjHiXE).

## Watch the talk

[Breaking the Monolith: A Comprehensive Guide to Code Splitting Techniques](https://www.conf42.com/JavaScript_2023_Aleksandr_Guzenko_breaking_monolith_code_splitting_techniques) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
