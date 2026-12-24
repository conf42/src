# A side project with no time budget should be a monolith

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/side-project-monolith-lerna-to-dotnet

In short: Bervianto Leo Pratama (Mitrais) at Conf42 Cloud Native 2023 on moving a Lerna side project to a .NET monolith because his time, not scale, was the constraint

The scarcest resource on most side projects isn't CPU, it's the evenings. At Conf42 Cloud Native 2023, Bervianto Leo Pratama, Software Engineer at Mitrais, told the story of moving his self-hosted password manager from a Lerna monorepo of Vue.js and Feathers.js to a single .NET web app, and his takeaway is refreshingly unfashionable: re-scope to the time you actually have, and don't be shy about starting with a monolith.

It is a short talk, a lightning-length case study rather than a tutorial, and it says what it needs to.

## What was he building?

The goal is a simple service to manage his personal passwords and secrets, in the spirit of LastPass or Bitwarden, but open source and self-hostable. The third goal is the one that drives everything else: easy to manage, which for him means something he can develop and run with limited time.

## Why did the Lerna setup stall?

The original structure was a Lerna monorepo with a `packages/` folder holding a Vue.js frontend and a Feathers.js backend, plus a database: three tiers, two projects. Two problems piled up.

First, context switching. His day job is .NET, so every session on the project meant switching his head into Node.js, then into frontend, then back to backend. Second, operations: with two projects to ship, he spent about a year thinking about the deployment target and the CI/CD strategy and never implemented either, because managing multiple projects alone was too much. Capacity, in the human sense, was the real bottleneck.

## Why a monolith, and why .NET?

He expects the obvious objection and answers it directly. Microservices might be the textbook answer, but with limited time they are hard for one person to run. A monolith means one service to deploy, and "it's more manageable for a person with limited time", Bervianto Leo Pratama said at Conf42 Cloud Native 2023. The new shape is two-tier: a web app, with the database as a separate service.

.NET won on familiarity, and because a .NET solution with multiple projects in one repository feels close to the Lerna pattern he was leaving, which made the move less of a rewrite of habits.

## Where did it land?

It shipped, which is more than the old setup managed. The app runs on AWS: Azure DevOps runs the pipelines, the web app is containerised with Docker and pushed to Amazon ECR, and AWS App Runner serves it from that image. The repository, `bervProject/SimplePasswordManagerService` on GitHub, is open for contributions and feedback.

Next on his list is clean architecture: separating the business logic from infrastructure such as the API and the database, moving towards modularity step by step rather than in one heroic weekend.

## What's the lesson?

Two lines from his summary are worth keeping on a sticky note. Re-scope your project to your available time and your needs. Don't hesitate to start from the monolith, and split it into services later if the project ever earns it.

Mixing Azure DevOps with AWS hosting also makes a quiet point: for a one-person project, pick the tools you already know on each layer rather than buying into a single vendor's whole stack.

## Who should watch

Anyone with a half-finished side project and an over-engineered architecture diagram for it. If you want deep .NET or AWS detail, this isn't that talk; it is about scoping decisions.

## Related Conf42 talks

- Lerna Ekmekcioglu on [moving from a monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws) at Conf42 Cloud Native 2022.
- Maksim Zemskov on [the glorious monolith and scaling with micro-frontends](https://www.conf42.com/JavaScript_2023_Maksim_Zemskov_glorious_monolith_scaling_application_microfrontends).
- Hamida Rebai on [.NET microservices in the Docker ecosystem](https://www.conf42.com/DevOps_2023_Hamida_Rebai_net_microservices_docker_ecosystem).

[Watch Bervianto Leo Pratama's talk](https://www.conf42.com/Cloud_Native_2023_Bervianto_Leo_Pratama_lerna_net_projects)

[Watch the talk on YouTube](https://youtu.be/x50kgLSLAYI).

## Watch the talk

[Why I'm moving Lerna projects to .NET projects?](https://www.conf42.com/Cloud_Native_2023_Bervianto_Leo_Pratama_lerna_net_projects) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
