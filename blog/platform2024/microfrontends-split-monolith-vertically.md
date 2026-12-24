# Microfrontends work best when one team owns the slice top to bottom

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/microfrontends-split-monolith-vertically

In short: Venkata Sai Manoj Pasupuleti at Conf42 Platform Engineering 2024 on splitting monolithic web apps into microfrontends owned by vertical teams

A one-line UI fix should not need a full regression run of the payment service. Venkata Sai Manoj Pasupuleti, a lead software developer at a FAANG company, made the case for microfrontends at Conf42 Platform Engineering 2024: split a monolithic web application into independently built, tested and deployed pieces, and give each piece to a team that owns both its UI and its API. His preferred cut is vertical (home page, cart, payments), not horizontal (one UI team, one API team).

It is a conceptual introduction, with an e-commerce site as the running example and no code, so it suits teams deciding whether to split rather than teams already mid-migration.

## What breaks in a monolithic web app?

He lists five problems, in an order most frontend leads will recognise from their own retros:

- **Tightly coupled code and scaling.** Frontend, integration layer (GraphQL in his diagram) and services (Node.js, Spring Boot, Python, Rust) ship as one unit. If the API layer needs more instances, you scale and redeploy everything.
- **Slow cycles.** A new hire has to understand the whole application before contributing, and a small UI change still needs testing across the frontend, integration and backend layers.
- **Cascading failures.** A minor bug in authentication can surface in the user dashboard, and the root cause is hard to find.
- **Technology lock-in.** One framework, one version of each library, everywhere.
- **Team coordination.** As teams grow they step on each other in shared CI/CD pipelines.

## What do you get from splitting?

Independent deployability is the headline. Each microfrontend is developed, tested and deployed on its own, so one team can release without waiting on the others. He described the ideal as "a very well choreographed dance where each team moves in sync with other without stepping on each other's toes," Venkata Sai Manoj Pasupuleti said at Conf42 Platform Engineering 2024.

Fault isolation is the one that matters most at 2am. In his e-commerce example, if payments has a problem, customers can still browse and add items to the cart; only checkout is down. And technology choice moves to the team: the home page team might pick React for its rendering needs while payments uses Vue.js, because that is what the team knows best.

The scaling argument extends to people. New teams take new microfrontends instead of piling onto one codebase.

## Where do microfrontends go wrong?

The best-practices section is where the talk earns its time:

- **Pick the split.** Vertical means one team owns a business capability end to end (the cart UI and the cart API). Horizontal means one team owns all UI, another all APIs. He says vertical is the more common choice and points to IKEA and Spotify as examples.
- **Define contracts.** Well-defined APIs between microfrontends, and no shared state coupling, so teams can iterate as long as they honour the contract.
- **Plan cross-app communication.** In a monolith, components just call each other; across microfrontends you need event-driven patterns, event buses or a global state manager.
- **Keep one look.** A design system and shared component libraries so the site feels like one product, not four apps stitched onto one page.
- **Keep one security model.** Consistent authentication, authorization and secure communication across every team's piece.

The closing list of companies using the approach includes Spotify, Amazon, IKEA and DAZN.

## Who should watch

Frontend and platform engineers weighing a split of a large web app, or managers who need the trade-offs in one place. If you want module federation configs or a migration story with numbers, this one stays at the whiteboard level.

## Related Conf42 talks

- Trishul Goel on [destructuring frontend monoliths with microfrontends](https://www.conf42.com/JavaScript_2021_Trishul_Goel_monolith_Microfrontends) at Conf42 JavaScript 2021.
- Saravana Balaji Srinivasan on [platform freedom with micro-frontends](https://www.conf42.com/JavaScript_2022_Saravana_Balaji_Srinivasan_platform_freedom_microfrontends).
- For the counter-argument, Maksim Zemskov on [scaling an application without microfrontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends).

[Watch Venkata Sai Manoj Pasupuleti's talk](https://www.conf42.com/Platform_Engineering_2024_Venkata_Sai_Manoj_Pasupuleti_microfrontends_platforms_applications)

[Watch the talk on YouTube](https://youtu.be/acHtXBDoS_o).

## Watch the talk

[Harnessing Microfrontends: Building Scalable, Reliable, and Secure Platforms for Complex Web Applications](https://www.conf42.com/Platform_Engineering_2024_Venkata_Sai_Manoj_Pasupuleti_microfrontends_platforms_applications) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
