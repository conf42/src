# AI coding should compose components, not spit out snippets

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/ml2025/ai-should-compose-components-not-snippets

In short: Bit chief scientist Laly Bar-Ilan at Conf42 Machine Learning 2025 on components and the dependency graph as a shared language for devs, PMs and AI.

Ask your code assistant for a button twice and it will happily write you two buttons. Laly Bar-Ilan, chief scientist at Bit, used her [Conf42 Machine Learning 2025](https://www.conf42.com/ml2025) talk to argue that the fix is architectural: teach AI to think in reusable components and their dependency graph, so it composes features from what already exists instead of generating fresh, isolated code every time.

It is a vendor talk in the honest sense. The ideas stand on their own, and the demo shows Bit's own platform and its model, Hope AI.

## Programming history is a story of bigger building blocks

Bar-Ilan opens with a quick tour: punch cards in the 1940s, assembly, Fortran and COBOL, C, then C++ and Java organising code around real-world objects, then JavaScript, Python and PHP hiding memory allocation and compilation. Each step moved further from the hardware and toward human intent, and each step made the unit of communication bigger. Her term for prompt-driven coding is a "semi-natural language": a dialect of English with domain jargon.

The punchline of the history lesson is that the next unit is the component. Not a register move, not a function, but a header, a shopping cart, a payment flow.

## Components are words; the dependency graph is the grammar

At Bit, components model the whole code base, front end and back end: every entity, database handler, algorithm and microservice. Each one hides its implementation, tests, configuration and versioning behind an API and docs. Her image is an iceberg: you see the tip, and the tip is all you or the model need.

The dependency graph is the syntax. A header depends on a logo, an avatar and a navigation menu; the menu uses a search box, which uses a button and a search service. Read that way, the graph is a live map of the organisation's product functionality, visible to non-engineers, and the first place to look before building anything new.

## Tokens versus a political map

The sharpest analogy in the talk: when a model reads code it sees tokens, like a topographical map with exact terrain and no borders. Humans see a political map, with features, boundaries and connections. Handing the model components and the graph gives it the political map directly, instead of making it infer meaning from import statements scattered across repositories.

That changes the task from generation to composition, which is easier. It also protects IP, since the model sees interfaces rather than implementations, and keeps context lean.

## Top down, then bottom up

The workflow she shows is hybrid. A prompt like "build a news platform" makes the model propose an architecture of components first. It searches the graph for ones to reuse, then goes bottom up: modify existing components where needed, generate the glue code, and generate new components only for what's missing. After human review, the new components join the graph and are reusable by everyone.

Because components are runnable and testable, you can check a change and its impact on the rest of the graph before it ships.

## Keeping humans in the loop

The closing section is about control, and it's the part worth arguing about. Reading a component's docs and tests is easier than reviewing a wall of generated lines. Isolated components give you granular permissions, so a misbehaving piece can be reviewed or replaced without risking the whole system. Product managers and designers can open and review pull requests on components, which pulls them into the development loop. Her closing line, roughly: git blame only tells half the story now.

## Who should watch

Tech leads worried about AI-generated duplication rotting a large code base, platform teams thinking about internal reuse, and anyone curious how architecture-first prompting differs from autocomplete. If you need evaluation numbers on code quality, the talk doesn't offer any.

## Related Conf42 talks

- [AI integration for developers: ChatGPT and Copilot in long-term projects](https://www.conf42.com/DevOps_2024_MihaelaRoxana_Ghidersa_integration_leveraging_chatgpt), Mihaela-Roxana Ghidersa (Signant Health), Conf42 DevOps 2024
- [Building a design system in limited timeframes](https://www.conf42.com/Machine_Learning_2024_Elena_Shabanova_building_design_system), Elena Shabanova (PolyAI), Conf42 Machine Learning 2024
- [Build the next evolution of composable architecture using GraphQL](https://www.conf42.com/Site_Reliability_Engineering_2022_Priya_Singh_evolution_of_composable_architecture_graphql), Priya Singh (MuleSoft), Conf42 SRE 2022

[Watch Laly Bar-Ilan's talk](https://www.conf42.com/Machine_Learning_2025_Laly_BarIlan_language_components_understand)

[Watch the talk on YouTube](https://youtu.be/qw1pubdZ6i8).

## Watch the talk

[Speaking the Same Language: How Components Let AI (Finally) Understand You](https://www.conf42.com/Machine_Learning_2025_Laly_BarIlan_language_components_understand) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
