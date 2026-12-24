# Storybook replaces the local hacks you write to see a button state

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/js2021/storybook-stops-janky-button-code

In short: Milecia McGregor (Iterative) at Conf42 JavaScript 2021 on component-driven development with Storybook in Redwood, from generated stories to documented states

Every front end developer has hard-coded a prop, faked an API response or flipped a boolean in a running app just to see what a component looks like in a state the real data won't produce today. At [Conf42 JavaScript 2021](https://www.conf42.com/js2021), Milecia McGregor, Developer Advocate at Iterative, argued that Storybook makes that dance unnecessary, and showed how Redwood wires it in from the first command so you never have to retrofit it.

It's a friendly, hands-on talk: a short case for component-driven development, a live build of one button component in a fresh Redwood app, and a slide on adding Storybook to a project that isn't Redwood.

## What does component-driven development buy you?

McGregor's framing is that most of us already do it without naming it. Instead of pages that each carry their own self-contained components, you build loosely coupled pieces that accept props and handle whatever state the data arrives in. A component written for the reporting page then also works on the settings page, because it was never tied to one page's data.

Storybook is the tool that lets you develop those pieces in isolation. Her example is the humble button, with a primary state, a secondary state and a dark mode variant. Without isolation, checking each one means running the whole app, changing data, calling APIs or tweaking code by hand. "With storybook, you don't have to do all of the spaghetti code locally," Milecia McGregor said at Conf42 JavaScript 2021.

## Documentation and tests come along for free

The benefit she thinks gets overlooked is documentation. A new teammate, or you six months later, won't remember which props a component takes, what values they accept or what they do. A story records each state with the props that produce it, so the catalogue doubles as a living reference and, as business needs change, a history of how the component evolved.

Testing gets easier for the same reason. If a button needs to switch to a differently coloured loading state while data arrives, you can test that component on its own without rendering the full page or mocking a pile of APIs.

## Redwood generates the story before you ask

Redwood, in her words, is a full stack JavaScript framework (or a full stack Jamstack one): a React front end, a GraphQL server on the back end and Prisma handling the database, all present the moment you create an app, with Storybook included. Nothing is hidden; you can edit every generated file.

The demo runs `yarn create redwood-app` (with an optional TypeScript flag), then `yarn redwood generate page home /` for the root route. Redwood writes the page component, a test file and a Storybook story, and updates the routes. `yarn redwood storybook` starts the Storybook server, and the home page appears there already. She points out the use for permission-dependent pages: toggle a report page's columns per role in the story, without touching the app.

Then the button. `yarn redwood generate component` produces the same trio of component, test and story. The component takes two props, a type and a label, and a styled-components wrapper changes background and text colour based on the type. In the story she builds a template that takes args, binds a primary export to it, then copies it for secondary and dark. All three appear in Storybook side by side, no app changes required.

She mentions one more Redwood command that takes a GraphQL schema and generates the server types, resolvers, pages and components that fetch the data. It isn't demoed, but it explains why she says Redwood makes development oddly fast.

## Not on Redwood?

Storybook drops into an existing React (or other framework) project with one command run at the project root that writes the configs. She adds the honest caveat that you will then debug it, "because it's never that easy."

## Who should watch

Developers who haven't tried Storybook yet, and teams with a component library that lives only in people's heads. If you already run Storybook daily, the Redwood generators are the new part. Tables, she notes, benefit most: missing columns and odd empty states are exactly what's hard to force in a running app.

Related Conf42 talks:

- Andrew Knight on [visually testing components](https://www.conf42.com/JavaScript_2022_Andrew_Knight_visually_testing_components) at Conf42 JavaScript 2022.
- Elena Shabanova on [building a design system](https://www.conf42.com/Machine_Learning_2024_Elena_Shabanova_building_design_system) at Conf42 Machine Learning 2024.
- Andrew Desmarais on [building apps with web components](https://www.conf42.com/JavaScript_2021_Andrew_Desmarais_app_web_components), also at Conf42 JavaScript 2021.

[Watch Milecia McGregor's talk](https://www.conf42.com/JavaScript_2021_Milecia_McGregor_Storybook_Redwood)

[Watch the talk on YouTube](https://youtu.be/PfaI_h6uDaw).

## Watch the talk

[Using Storybook to Maintain Components in Redwood](https://www.conf42.com/JavaScript_2021_Milecia_McGregor_Storybook_Redwood) at Conf42 JavaScript 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
