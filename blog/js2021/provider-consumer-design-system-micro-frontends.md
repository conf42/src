# Why your design system breaks micro frontends, and the split that fixes it

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/provider-consumer-design-system-micro-frontends

In short: Azizi Yazit (Trovicor Intelligence) at Conf42 JavaScript 2021 on a provider-consumer design system with headless UI for independently deployed micro frontends

Micro frontends promise independent deployments, then a shared design system quietly takes them away: bump the button package and every app has to rebuild. Azizi Yazit, GUI Architect at Trovicor Intelligence, tackled that tension in his Conf42 JavaScript 2021 talk, [Design System For Micro-Frontends](https://www.conf42.com/JavaScript_2021_Azizi_Yazit_System_MicroFrontends). His answer is to split the design system in two: a slow-moving provider with tokens and headless logic, and a consumer layer each team owns.

## What both sides want

He sets up the two definitions first. Micro frontends are independently deployable frontend apps modelled around business domains, valued for incremental change, independent deployment and autonomous teams. A design system is a collection of reusable components guided by clear standards, with documented components, a living style guide (Storybook in his examples) and a single source of truth for design. He then scores two common ways of shipping a design system against the three micro frontend goals.

## Centralised: versioned packages

A core team maintains the components and publishes them to npm or an internal registry like Verdaccio or Nexus; apps pick a version in package.json. Incremental change is easy, since each app upgrades when it wants. But every change means consumers recompile and redeploy, contributions go through pull requests reviewed by the core team, and teams have to coordinate on who stays on which version. Not independent, not autonomous.

## Independent: Module Federation

With webpack 5 Module Federation, the design system deploys like an app and consumers fetch components over the network at runtime. No recompiling. The catch: there is only one live version, so a breaking change pushed by accident hits every consumer at once. Avoiding that needs coordinated releases across teams and a lot of testing across all the apps, which is the coupling micro frontends were meant to remove.

## The provider-consumer split

Yazit said at Conf42 JavaScript 2021: "Then my recommendation is to use a design system called provider consumer design system."

The **provider design system** holds what rarely changes: the colour system, spacing system, icons, typography and fonts, small atomic components meant to be customised, and composite components built with two patterns:

- **Headless UI**: the provider ships the UI logic and interaction handling, and the consumer decides the look and feel. He shows a combobox built this way in React, Angular and Vue.
- **Compound components**: a complex component delivered as a set of named parts (header, body, title) the consumer assembles.

Each team's **consumer design system** customises the atomic components and implements the composite ones on top of the headless logic. The split is abstraction versus implementation: the provider owns behaviour, the consumer owns appearance.

Because the provider changes rarely, keeping it as a versioned npm package (with the recompile that implies) is acceptable. Day-to-day UI changes live in each team's consumer layer and deploy with that team's app, so one team's breaking change no longer cascades into everyone else's.

## Who should watch

Frontend architects running, or about to run, micro frontends with a shared component library, especially across different frameworks. It is a short, conceptual talk with diagrams and brief headless UI snippets, not a full implementation.

## Related Conf42 talks

- Tomasz Krajewski on [micro frontend foundations](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations), from the same event, including a design system shared across apps.
- Milecia McGregor on [using Storybook to maintain components in Redwood](https://www.conf42.com/JavaScript_2021_Milecia_McGregor_Storybook_Redwood), also at Conf42 JavaScript 2021.
- Elena Shabanova on [building a design system in limited timeframes](https://www.conf42.com/Machine_Learning_2024_Elena_Shabanova_building_design_system) at Conf42 Machine Learning 2024.

[Watch Azizi Yazit's talk](https://www.conf42.com/JavaScript_2021_Azizi_Yazit_System_MicroFrontends)

[Watch the talk on YouTube](https://youtu.be/51tTd1vl5CM).

## Watch the talk

[Design System For Micro-Frontends](https://www.conf42.com/JavaScript_2021_Azizi_Yazit_System_MicroFrontends) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
