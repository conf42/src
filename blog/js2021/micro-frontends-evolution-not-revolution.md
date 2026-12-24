# Micro frontends, or how to swap Angular for React one app at a time

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/micro-frontends-evolution-not-revolution

In short: Tomasz Krajewski (Frontend House) at Conf42 JavaScript 2021 on micro frontend foundations, shell apps, mixed-stack teams and step-by-step migration

If your backend went microservices years ago and your frontend is still one big app, Tomasz Krajewski, Tech Lead at Frontend House, has a short primer for you. His Conf42 JavaScript 2021 talk, [Micro Frontends - foundations](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations), walks from monoliths to distributed systems to micro frontends, then makes the case with four use cases, the strongest being a technology migration done piece by piece instead of a rewrite.

It is a foundations talk, as the title promises: concepts, diagrams and trade-offs rather than code. A good first talk on the topic, and a quick one.

## Monolith versus distributed, the honest version

He starts with the two shapes most of us know. The monolith, with a Ruby on Rails app as the example, puts frontend, backend and database in one application: easy to start, simpler data security, a reduced choice of technologies, little modularity, and hard to scale as complexity grows. The distributed approach splits functionality into microservices (patients, hospital, payments, auth in his healthcare example) behind an API gateway, with GraphQL federation as an example of the pattern. It scales and performs under heavy traffic, but costs more complexity up front, is harder to debug, harder to prove secure, and response time grows with the number of nodes a request crosses.

## So what is a micro frontend?

The same distributed idea, applied to the web app. Instead of one app containing every module, you build separate micro apps (in his example schedule, video call, user profile and notifications), and a shell app composes them, playing the role the API gateway plays on the backend. The user sees one app. Each micro app can talk to microservices directly, through a single API, or get its data from the shell.

His pros and cons list is short. Each module is a self-contained app with its own ecosystem and its own API integration, modularisation makes scaling easy, and independent teams can work on the same frontend. The catch is that good communication between apps is the key, and the architecture is complex to set up. Frameworks help: Bit, webpack 5 with Module Federation, single-spa and OpenComponents. He has used Bit with React and recommends its tutorials.

## Why would you want one?

Four reasons, all from the healthcare example:

- **Independent teams on mixed stacks**: a React team owns the schedule app, an Angular team the video call app, a vanilla JS developer the shell. Staffing gets easier because teams do not all need the same skills.
- **Technology migration**: move from Angular to React one module at a time, starting with the schedule app behind an adapter.
- **Reusable micro apps**: the same video call app inside the patient, doctor and ambulance driver apps, as long as it exposes the right communication interface.
- **One design system across apps**: three apps with the same branding share a component package documented in Storybook, which becomes the foundation of a design system.

The migration case is the one that sells it. Krajewski said at Conf42 JavaScript 2021: "So following the rule, make an evolution, not a revolution." Teams can also try a different technology on one module without rewriting the whole app.

He closes with companies that use the approach, among them Zalando, Microsoft, Leroy Merlin and Starbucks, and a final rule: choose your technology with surgical precision, picking the one that fits each business problem.

## Who should watch

Frontend developers and leads who have heard the term and want the map before choosing a framework, or who need a quick explainer to share with a team considering the switch. If you already run Module Federation in production, skip ahead to the related talks.

## Related Conf42 talks

- Azizi Yazit on a [design system for micro frontends](https://www.conf42.com/JavaScript_2021_Azizi_Yazit_System_MicroFrontends), from the same event.
- Trishul Goel on [destructuring frontend monoliths with micro frontends](https://www.conf42.com/JavaScript_2021_Trishul_Goel_monolith_Microfrontends), also at Conf42 JavaScript 2021.
- Maksim Zemskov's counterpoint, [scaling an application without micro frontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends), at Conf42 JavaScript 2023.

[Watch Tomasz Krajewski's talk](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations)

[Watch the talk on YouTube](https://youtu.be/ydG6j83DTnU).

## Watch the talk

[Micro Frontends - foundations](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
