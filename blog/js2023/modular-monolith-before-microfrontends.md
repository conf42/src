# You probably don't need microfrontends, you need module boundaries

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/modular-monolith-before-microfrontends

In short: Maksim Zemskov (Yandex) at Conf42 JavaScript 2023 on scaling a 20-year-old frontend with isolated modules, linted boundaries and Feature-Sliced Design

Microfrontends solve one problem really well: keeping teams from tripping over each other's code. At Conf42 JavaScript 2023, Maksim Zemskov, lead software engineer at Yandex, argued that you can get almost all of that inside a single repository, and showed how the Yandex Direct advertising platform, whose frontend had several million lines of code when he joined, scaled without splitting into microfrontends at all.

He leads the infrastructure team for Yandex Direct, a codebase over 20 years old. The talk is the playbook his team ended up with.

## Why do monoliths stop scaling?

Not because of hard algorithms or complicated UIs, he says, but because of coupling. In the worst case, two modules that depend on each other have two connections; three can have six; four can have twelve. Keep going and you get a big ball of mud, where every task means reading half the codebase. A monolith makes this easy because nothing stops you importing anything from anywhere.

Microfrontends fix that by force: separate applications, often separate repositories, talking through public APIs or events. You also get independent teams, release cycles and rollbacks. The bill is real, though: complex integration infrastructure, a deep understanding of your bundler, SSR as a distributed system, backward-compatible contracts between apps, and shared dependency upgrades. Anyone who has tried to bump React across a fleet of microfrontends will recognise that last one.

## What makes a monolith glorious?

His answer: keep one repository, one release and easy code reuse, but enforce boundaries with tools. As Maksim Zemskov said at Conf42 JavaScript 2023, "Software architecture is mostly about rules and constraints that lead to the creation of flexible and scalable system." The difference between a regular monolith and a good one is that the rules exist and linters check them.

The building block is the module: a cash balance widget, a data filter, a sidebar or a whole page, each responsible for one product or technical feature, with bigger modules composed from smaller ones.

## Inside a module: segments with one-way imports

Every module follows the same internal layout, so engineers can move between them. He borrows segments from Feature-Sliced Design (UI, model, API and shared utility code, for example) and orders them like clean architecture layers: UI can use model and API; model can use API but nothing from UI. That settles arguments such as whether a state manager may show a toast after saving. It may not; that's the UI's job.

## Between modules: one door, kept small

Isolation is the part that keeps change safe:

- **No global side effects.** No patching globals or loading polyfills from a module, because other modules will quietly start depending on it.
- **A public API.** An `index` file at the module root is the only thing others may import, enforced with ESLint and plugins such as eslint-plugin-boundaries. Yandex Direct uses plain ES module re-exports of React components, Redux selectors and actions, which costs no extra infrastructure and works with code analysers, so the dependency graph can drive selective test runs.
- **Keep the API small.** Fewer exports, fewer props, simpler data structures. Every extra field is another dependency.
- **Isolated styles.** With CSS modules, select only by classes and pseudo-classes, never import another module's CSS, pass a class name as a prop if you must override, and don't define new custom properties inside modules, since they're global too. Stylelint enforces it.
- **Isolated data.** No single global store and no exposing a module's store wholesale. Each module owns its data and exposes CQRS-style read and write operations, with subscriptions for UI updates and read-only types (or `Object.freeze`, at a runtime cost) to stop mutation.

## A shared runtime, sized with care

Modules need common ground: bundler features, environment variables, browser and Node.js targets, and core libraries. The Yandex Direct runtime pins TypeScript, React and Redux, because the public APIs depend on them, plus conveniences like the HTTP client, router and component library. A bigger runtime is riskier to change, since every change hits all modules at once; a smaller one means reinventing things per module.

## Deciding where code goes

For decomposition he recommends Feature-Sliced Design, which Yandex Direct has used for over two years. Its six layers import in one direction only, from app down to shared, and modules on the same layer can't import each other. The downside he admits is a steep learning curve, so write documentation with examples from your own app.

"Developing a monolith like this requires some additional effort, but it's still a lot less effort compared to adapting a microfrontend architecture," he added. In his view there is only one objective reason to adopt microfrontends: you need teams fully isolated, with their own technologies, processes and releases.

## Who should watch

Frontend leads staring at a growing monolith and a microfrontends proposal, and teams already on Feature-Sliced Design who want the reasoning behind the rules. His starter kit: TypeScript, ESLint and Stylelint for the rules, and dependency-cruiser to police imports.

## Related Conf42 talks

- Trishul Goel on [moving from a monolith to microfrontends](https://www.conf42.com/JavaScript_2021_Trishul_Goel_monolith_Microfrontends) at Conf42 JavaScript 2021, for the opposite path.
- Tomasz Krajewski on [microfrontend foundations](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations) at Conf42 JavaScript 2021.
- Saravana Balaji Srinivasan on [platform freedom with microfrontends](https://www.conf42.com/JavaScript_2022_Saravana_Balaji_Srinivasan_platform_freedom_microfrontends) at Conf42 JavaScript 2022.

[Watch Maksim Zemskov's talk](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends)

[Watch the talk on YouTube](https://youtu.be/d56HS4iQAtM).

## Watch the talk

[Glorious Monolith: Scaling an application without microfrontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
