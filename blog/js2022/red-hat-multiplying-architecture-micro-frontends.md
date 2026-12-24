# One React editor, four homes: Red Hat's multiplying architecture

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/red-hat-multiplying-architecture-micro-frontends

In short: Saravana Balaji Srinivasan (Red Hat) at Conf42 JavaScript 2022 on running the same micro-frontends in VS Code, browser and GitHub extensions and the web

Red Hat's business automation editors have to run as a VS Code extension, a Chrome or Firefox extension, a GitHub extension and a plain web app, all from the same components. At Conf42 JavaScript 2022, [Saravana Balaji Srinivasan](https://www.conf42.com/JavaScript_2022_Saravana_Balaji_Srinivasan_platform_freedom_microfrontends), Software Engineer at Red Hat, explained the framework his team built on top of micro-frontends to make that work, which they call the multiplying architecture, and the webpack feature that fixed its last big problem.

The talk is partly a micro-frontends primer and partly a case study from migrating jBPM, Red Hat's legacy business automation product, to a stack that can keep up with future technology.

## Why those four platforms?

The components are developer tooling: editors such as the DMN editor, which shows business rules graphically, and the BPMN editor. Developers live in VS Code, the browser and GitHub, so that's where the editors had to go. The requirements were multiple distributions with minimal code changes, plus a bridge to future tech stacks, so a team on React today could move to Vue later.

## How do you split a front end?

Srinivasan compares three strategies. A modular monolith breaks the front end into smaller UIs that share libraries but stay tightly coupled in one app. An integrated application splits them into separate apps composed at build time. Micro-frontends split the UI into separate applications composed at runtime, in the sense of Cam Jackson's definition: independently deliverable front-end applications composed into a greater whole.

He's practical about granularity. In the DMN editor the header is small, so whether it deserves its own micro-frontend is a team decision; an e-commerce header with profile, search and nested dropdowns clearly does. He also covers the backend-for-frontend pattern (BFF, as he notes, not best friends forever): each micro-frontend talks only to its own BFF, which translates backend responses, and micro-frontends talk to each other only through the container app shell.

## Runtime or build-time integration?

Runtime integration loads a deployed bundle like `c.js` into the container when needed: teams deploy whenever they like, but the setup is more complex. Build-time integration ships components as npm packages: easy to set up, but every change or new dependency means rebuilding the whole application.

Then there's styling, where one micro-frontend's CSS can override another's. Iframes isolate them, but he doesn't want to go back there. "I feel that nobody will prefer to use iframes," Saravana Balaji Srinivasan said at Conf42 JavaScript 2022.

## What is the multiplying architecture?

The answer is abstraction, which he ties to Ralph Johnson's line that architecture is about the important stuff. The framework has four parts:

- **Channel**: the platform, such as the VS Code extension, browser extension, GitHub extension or online web app.
- **View**: the React web components.
- **Envelope**: the layer between channel and view that passes data both ways.
- **Editor**: the tool itself, for example the BPMN or DMN editor.

The envelope renders components in a div rather than an iframe and isolates their context, so teams stay autonomous with their own release cycles, and the whole thing is TypeScript, so it's type safe. In the code walkthrough from the kie-tools examples, each micro-frontend has an API folder with abstract methods the channel exposes to the envelope and the other way round, an embedded component that kicks off the view, and an envelope folder holding the React view. The same to-do list micro-frontend then runs inside a VS Code extension and in a web app that lists the other examples (a ping-pong demo and a base64-to-PNG converter).

## What broke when it all came together?

Duplicated libraries. Three micro-frontends each depending on React meant three copies of React in the container, and a bundle that kept growing. The fix was Module Federation, added in webpack 5: the `ModuleFederationPlugin` declares the remotes for each micro-frontend and shares dependencies like React across them, which also gives runtime integration. On the React side, lazy imports load each micro-frontend only when its route is visited.

With that in place, the team got multiple distributions with minimal code changes, runtime integration, autonomous teams, no duplicate libraries, and the bridge to future stacks they wanted.

## Who should watch

Front-end architects weighing micro-frontends, and anyone who needs one UI to ship as a web app and as editor or browser extensions. The examples are in the kie-tools repository under kiegroup on GitHub.

## Related Conf42 talks

- [Micro Frontends - foundations](https://www.conf42.com/JavaScript_2021_Tomasz_Krajewski_Micro_Frontends_foundations) by Tomasz Krajewski at Conf42 JavaScript 2021.
- [Destructuring frontend monoliths with Microfrontends](https://www.conf42.com/JavaScript_2021_Trishul_Goel_monolith_Microfrontends) by Trishul Goel at Conf42 JavaScript 2021.
- [Glorious Monolith: Scaling an application without microfrontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends) by Maksim Zemskov at Conf42 JavaScript 2023, for the counterargument.

[Watch the talk on YouTube](https://youtu.be/x4JWTDvwVGM).

## Watch the talk

[Platform freedom with Micro-frontends](https://www.conf42.com/JavaScript_2022_Saravana_Balaji_Srinivasan_platform_freedom_microfrontends) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
