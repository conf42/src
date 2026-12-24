# Feature-Sliced Design puts every front-end file in one of six layers

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/js2024/feature-sliced-design-six-layers

In short: Aleksandr Guzenko (IT_ONE) at Conf42 JavaScript 2024 on Feature-Sliced Design as an off-the-shelf architecture that keeps front ends maintainable

Every front end reaches the day when adding a button means touching nine files and nobody remembers why. At Conf42 JavaScript 2024, Aleksandr Guzenko, Tech Lead at IT_ONE, argued that most teams should stop inventing architecture per project and adopt a ready-made methodology, and made the case for his favourite: Feature-Sliced Design (FSD), which sorts an application into six layers from shared UI kit up to the app shell.

It's a compact introduction, aimed at developers who have never used a named front-end architecture. Guzenko says plainly that FSD is not the only answer, just the one he likes best.

## What makes a front end good or bad?

He names three qualities. Business efficiency, how well the app helps the business earn money, is mostly about business decisions and outside the developer's hands. That leaves two for engineers. Scalability is how fast you can add a feature or module. Maintainability is how easy the app is to change over years; when it's high, development costs grow slowly, and when it's low, you eventually reach the point where rewriting is cheaper than changing anything.

## Why can't we just write good apps?

Because the balance between scalability, maintainability and delivery speed is set under bad conditions. The future is unclear at the start. As Aleksandr Guzenko said at Conf42 JavaScript 2024: "the most important decisions we had to, we have to make at the beginning when we have the least information." Requirements change mid-build, usually when a manager arrives with a new concept and half the code goes. Time is limited. And every application is different, so the best solution for one doesn't carry over to the next.

## Three ways out

Guzenko lists three universal options. Become an architecture master: the longest and hardest path, many patterns and many mistakes, and even then your team may not share the knowledge. Use a few well-known practices everywhere: easier and better than nothing, though with the risk that every problem starts to look like a nail. Or use an out-of-the-box solution, which he calls the most efficient, because the rules and the docs already exist.

## What is Feature-Sliced Design?

FSD is a set of rules and conventions for organising code, built on four foundations: SOLID principles, public APIs for modules, low coupling with high cohesion, and FSD's own rules. The core rule is the layering. An application is split into up to six layers:

- **Shared**: the most abstract layer, with no business knowledge, such as buttons, selects, inputs and layouts.
- **Entities**: business objects such as user, post and comment, with their UI and data fetching.
- **Features**: user actions, such as liking or reposting a comment, deleting a post or updating a profile.
- **Widgets**: compositions of entities and features, such as a post card with its repost, comment and download actions.
- **Pages**: high-level composition of a whole page.
- **App**: global styles, types, providers such as routing and theming, and the exported application object.

Layers below App can hold slices (user, post, comment in Entities), and slices split into segments such as UI, model and API. One version note he flags: diagrams from the first version of FSD show a Processes layer, which is deprecated in version 2. The FSD team also publishes a decomposition cheat sheet for working out which layer a piece of a feature belongs to.

## Why FSD rather than something home-grown?

His five reasons: it combines time-tested patterns with rules aimed at modern front ends, having been released in 2020; it has a community and a documentation site, so onboarding a newcomer means sending a link; it bundles the experience of many experienced developers, with a core team contributing almost every week; it fits projects from a to-do list to dashboards with very large codebases; and once learned, it applies everywhere, so you stop reinventing.

## Who should watch

Front-end developers and leads on a growing React or similar codebase who want a vocabulary for structure and a starting point. Architects who already run a layered or modular front end will find it familiar; the useful part is the layer-by-layer breakdown. The talk stays at the level of concepts, so follow up with the FSD website at feature-sliced.design for import rules and examples.

## Related Conf42 talks

- Karan Balkar on [clean code](https://www.conf42.com/JavaScript_2021_Karan_Balkar_Clean_code).
- Luca Mezzalira on [hexagonal architecture for serverless](https://www.conf42.com/JavaScript_2021_Luca_Mezzalira_hexagonal_architecture_serverless).
- Mihaela-Roxana Ghidersa on [the many faces of architecture](https://www.conf42.com/JavaScript_2021_MihaelaRoxana_Ghidersa_many_faces_architecture).

[Watch Aleksandr Guzenko's talk](https://www.conf42.com/JavaScript_2024_Aleksandr_Guzenko_3_architecturaldebt_featuresliceddesign_cleancode)

[Watch the talk on YouTube](https://youtu.be/RZ1tmO7Au5U).

## Watch the talk

[Preventing architectural debt with Feature-Sliced Design: a case for clean code](https://www.conf42.com/JavaScript_2024_Aleksandr_Guzenko_3_architecturaldebt_featuresliceddesign_cleancode) at Conf42 JavaScript 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
