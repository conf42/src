# Git submodules, the monorepo you already have installed

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/js2023/git-submodules-instead-of-monorepo

In short: Vadim Tsaregorodtsev (Emerging Travel Group) at Conf42 JavaScript 2023 on sharing Next.js code across three travel products with Git submodules

You build feature X on project A. Months later you build it again on project B, by copying it. The third time, on project C, neither copy looks like the original. At Conf42 JavaScript 2023, Vadim Tsaregorodtsev, lead software engineer at Emerging Travel Group (ETG), tells this Groundhog Day story, with Bill Murray as the recurring guest, and explains why his team skipped both a monorepo and shared npm packages and went with plain Git submodules.

## Three products that look the same until they don't

ETG runs hotel booking brands in B2C and B2B, and Tsaregorodtsev leads the front end of the B2B transportation products: flight tickets, rail tickets and transfers. All three are Next.js apps with the same set of pages, a similar domain, similar services and similar supplier work. They are still not one app painted three colours. They have different backends in different languages, plenty of non-overlapping edge cases, and each needs its own release cycle and versioning, even for the same feature.

## Why not a monorepo?

It is the obvious answer, and he rejects it for this team. A single Git history across products that release independently is confusing. Monorepo tooling can scope history and releases per project, but that is one more technology for a small front-end team to learn and maintain, and he would end up as the bus factor of one. He is honest about the other side too. Vadim Tsaregorodtsev said at Conf42 JavaScript 2023: "It's much simpler to copy a feature from one project to another rather than continuously maintain an abstraction that's only beneficial in a couple of cases." He points to Dan Abramov's talk on the WET codebase for more on over-abstracting.

## Why not packages?

The company already runs a polyrepo with shared packages: a dedicated team owns the UI component library, and Yarn installs it straight from a Git URL, no private registry needed. The flow is intuitive: do the work, bump the version, set it in the app. It works well for components, which you can test in Storybook, and for helpers, which you can unit test. It falls apart for bigger pieces, like a custom Next.js `_app` that wires up the Apollo client and a generic `getInitialProps` for every page. To test that in a separate repo you'd need to rebuild half the project's infrastructure there. `yarn link` gets you through development, but at that point you are reinventing workspaces.

## How submodules fill the gap

A submodule is just a Git repository, referenced from the parent by a commit instead of a version in `package.json`. `git submodule add <url>` creates a `.gitmodules` file (name, path, URL) and an entry that `git diff` shows is a commit hash. `git submodule update --remote --init` fetches the files; ETG wraps it in a Yarn script for local work and CI. The result is an ordinary directory in the project.

The workflow needs teaching, even though it is good old Git. Change something inside the submodule, commit and push there, then commit the updated pointer in the parent repo too. Branching is where it gets clever. By default a submodule tracks the default branch, which would push every change onto every product. So ETG uses the shared repo's main branch as a sync point and gives each product its own core branch (Avia, railways, transfers). A feature branch is merged into, say, the Avia core branch, and the other products pull from main only when they need the feature. That inverts the package model, where one production line forces every app onto each update.

The side benefits are the selling point. IDE search covers the shared code like any other folder. The submodule holds plain TypeScript, imported without a build step, so there's no waiting for a library pipeline. Lint, tests and build run once for app and shared code together. You can share large chunks of application logic, not just components. And moving the copied features into the submodule turned up several typos that had been copy-pasted from project to project.

## Rules learned in a year

- Treat the submodule as a dependency: it must not import from the app, though it can rely on the app's other dependencies, the way a React state manager expects React.
- Share translations for shared text so translators don't do the work three times.
- Tag releases (his example is v1.0.17) so a production bug can be reproduced against the submodule code that shipped.
- Keep files small for tree shaking: if project C needs ten of a hundred helpers, split them.
- When two projects need the same feature at once, agree on the interface, let one team build the shared part and the other its own side, then swap.
- Document all of it; that becomes the onboarding guide.

## Who should watch

Small front-end teams running several similar apps that need independent releases, especially if a monorepo migration sounds like a quarter you don't have.

## Related Conf42 talks

- Maksim Zemskov on [scaling an application without microfrontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends) at Conf42 JavaScript 2023.
- Aleksandr Guzenko on [code splitting techniques](https://www.conf42.com/JavaScript_2023_Aleksandr_Guzenko_breaking_monolith_code_splitting_techniques) at Conf42 JavaScript 2023.
- Saravana Balaji Srinivasan on [platform freedom with microfrontends](https://www.conf42.com/JavaScript_2022_Saravana_Balaji_Srinivasan_platform_freedom_microfrontends) at Conf42 JavaScript 2022.

[Watch Vadim Tsaregorodtsev's talk](https://www.conf42.com/JavaScript_2023_Vadim_Tsaregorodtsev_git_submodules_monorepo)

[Watch the talk on YouTube](https://youtu.be/9dcL-KqjBqA).

## Watch the talk

[Git submodules: we have monorepo at home](https://www.conf42.com/JavaScript_2023_Vadim_Tsaregorodtsev_git_submodules_monorepo) at Conf42 JavaScript 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
