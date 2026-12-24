# API-first is mostly about ending the frontend-backend waiting game

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/api-first-ends-frontend-backend-waiting-game

In short: Tiago Barbosa of Rely.io at Conf42 DevOps 2025: agree the API contract first, treat the API as a product, and new integrations come cheap.

The usual way a feature gets built has a hidden queue in the middle: the frontend team mocks the data it needs, files a ticket, and waits for the backend team to get to it. At Conf42 DevOps 2025, Tiago Barbosa, Head of Developer Relations at Rely.io (an internal developer portal company), argued that API-first development removes that queue by moving the hardest decision, the API contract, to the very start, and showed how it let Rely.io ship integrations it never planned for.

## Code-first puts the contract in the middle

Tiago walks through the familiar sequence. The frontend builds screens on fake requests, asks the backend for an endpoint, and keeps adding complexity while the ticket waits for hours, days, or a few weeks. When the backend finally picks it up, the data the frontend assumed may not exist, or there is a security limit nobody considered. The two teams then agree a contract, the backend publishes a mock, and the frontend refactors to match it. The most important decision of the project got made after half the code was written.

Waiting engineers are expensive, so managers move them onto other work, and now you also pay for context switching. Nobody ends the sprint happy.

## Agree first, then build in parallel

In the API-first version the frontend, backend and product owner (plus design or UX if they are involved) start together and agree the contract up front. That first step takes longer, Tiago admits, possibly days or weeks. After it, the backend publishes a mock straight away, the frontend builds against it, and both sides write production code concurrently. There is still back and forth, but it happens between people who agreed on the same thing, which takes most of the frustration out.

He names three principles: design first (anything left unresolved resurfaces later as rework), collaboration from the start (so no team feels like a ticket queue for another), and user-centric design (talk to the developers who will consume the API, not just your own assumptions). The product owner is in the room because an API is a product, even when nobody outside the company calls it.

## The payoff is integrations you didn't plan

The strongest part of the talk is Rely.io's own experience. Because the platform was built on its REST API, the team could add a Kubernetes operator that populates the software catalog from GitOps definitions, a Visual Studio Code integration, Terraform provisioning, a Raycast extension for checking services from any screen, and AI agents, all on the existing API. Tiago stresses they never changed the API just to support an integration.

Customers did the same. One already had a Kubernetes operator with blueprints for teams, systems and domains, and pointed it at Rely.io's API in a couple of hours. Another wanted a security tool Rely.io had no plugin for, so they routed its violations through Logstash into the API in a couple of days instead of waiting for the roadmap. That operator pattern then became something Rely.io uses to onboard other customers.

## The boring practices that make it work

His checklist is deliberately unglamorous: clear, concise specs that follow existing standards for naming, methods and status codes; simple APIs, because complicated ones don't get adopted; documentation, even if it's only the OpenAPI spec; automated tests that check behaviour; and monitoring of both latency and usage. Usage data matters because it shows you the integrations people are building, such as calls from Azure DevOps pipelines, which tells you where to invest next. His view is that most of the design work has already been done by the industry, so read the standards before inventing tricks.

## Who should watch

Tech leads whose teams keep blocking each other across the frontend-backend line, and platform teams building anything other teams will integrate with. The talk is slides only and high-level, so if you already run contract-first with shared OpenAPI specs, the Rely.io customer stories are the part to watch.

## Related Conf42 talks

- [Arlemi Turpault on winning friends with API first](https://www.conf42.com/Chaos_Engineering_2022_Arlemi_Turpault_how_to_win_friends_and_influence_people_with_api_first).
- [Gil Zilberfeld on refactoring APIs to patterns](https://www.conf42.com/JavaScript_2023_Gil_Zilberfeld_apis_refactoring_patterns).
- [Barkatul Mujauddin on API testing](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing), for the automated-testing part of the checklist.

[Watch Tiago Barbosa's talk](https://www.conf42.com/DevOps_2025_Tiago_Barbosa_api_development_software)

[Watch the talk on YouTube](https://youtu.be/0tvUq5OD1Ug).

## Watch the talk

[API-First Development: Supercharging Your Software's Potential](https://www.conf42.com/DevOps_2025_Tiago_Barbosa_api_development_software) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
