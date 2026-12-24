# Start a platform team with one happy pilot team and free tools

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/platform-engineering-start-with-a-pilot-team

In short: Serg Hospodarets (William Hill) at Conf42 DevOps 2023 on why platform engineering and how to start, from Docusaurus to Backstage and JHipster

DevOps tells you what culture to aim for; it does not tell you how to get there across a hundred teams. At Conf42 DevOps 2023, Serg Hospodarets, Global Head of Engineering at William Hill, argued that platform engineering is that how, and then built a slice of one live: an application template from JHipster, published through Backstage, pushed to GitHub and deployed to AWS by its own pipeline.

He has gone from developer to leading organisations of more than 100 engineers and is still hands-on, which shows in the demo.

## Why platform engineering?

He asked ChatGPT what DevOps is and got a methodology: culture, guidance, and no starting point. Meanwhile the number of tools in the cloud native catalogue has exploded, and teams adopted them independently. The result is cognitive overload, no way to align architecture, no way for security and ops to roll out scans, patches or central monitoring (think Log4j, or a vulnerable dependency of a dependency in npm), and a business asking you to operate twice as fast, at the same quality, for less.

His analogy: DevOps is to platform engineering what ECMAScript is to JavaScript in the browser, a standard and an implementation. He cites the State of DevOps report for data showing platform engineering's impact on development velocity.

## Who is the platform for?

Treat the platform as a product. The main customers are internal developers, and the main metrics are their net promoter score and adoption. Before building one, settle the prerequisites: common CI/CD (GitLab, GitHub), cloud provider, target tech stack. If those are not decided, check whether you need a platform yet. His rough threshold: an engineering organisation of at least about 50 people, starting with 5 to 10 platform engineers drawn from a product team that already builds something reusable, plus ops and security.

The most important early decision is the pilot customer. Pull, never push: find a team that wants your solution and make it the happiest customer ever, because when someone else does the demo it is ten times more trusted than when you shout about your own platform. Eventually security and ops become customers too, delivering their own work through the platform.

## The tools, stage by stage

His maturity model runs from childhood to adolescence to maturity, and almost everything he shows is free:

- **Discoverability first.** A simple versioned docs site with Docusaurus (or Slate for API docs). Later, Backstage, open sourced by Spotify, as a scalable developer portal; Roadie if you want it as paid SaaS.
- **Front end.** Storybook as the component playground, plus your own React or Vue app templates.
- **Services.** JHipster generates monoliths, microservices and micro frontends from a CLI or the web, with authentication, database, caching and pre-commit static analysis bundled, and can wire in CI/CD and cloud providers.

The demo combines them. A Spring Boot and React app generated with JHipster becomes a Backstage software template; creating an app from it publishes a repository to GitHub, whose workflow installs dependencies, runs Terraform and deploys the front end to S3 behind CloudFront. The first attempt fails, and he takes it in good humour before the second run goes through.

## The million-dollar question is upgrades

Upgradability is where he gets most emphatic. By his figures, the yearly cost of updates for internal customers runs up to $20,000 for a small platform, around $80,000 for a medium one and half a million dollars or more for a large organisation, before you count the friction. Backstage does not solve this. JHipster's upgrade flow creates a branch with the new template version applied to each product's code base, codemods via Codeshift handle code transformations, and Renovate keeps dependencies current across languages.

## Tips from experience

Serg Hospodarets said at Conf42 DevOps 2023: "Treat your platform as a product as soon as possible." Business rarely cares about technology, so solve a business problem. Give internal teams Slack support and a developer portal, invest in a platform product manager, ship predictable releases with demos and newsletters, pair developers with UX for UI adoption, and get top-down support for bottom-up enablement. His jackpot strategy: deliver the platform to your company's external customers, and you stop being a cost centre. On his slides: prefer a golden path over a golden cage, and aim for a thinnest viable platform.

He collected the tools in an awesome-platform-engineering repository on GitHub, and he closes with: "The best day to start is always today."

## Who should watch

Engineering leaders deciding whether to fund a platform team, and the first engineers on one who need a tool list and a sequence.

## Related Conf42 talks

- Gal Bashan on [platform engineering as a product](https://www.conf42.com/DevOps_2023_Gal_Bashan_platform_engineering_product) at the same event.
- Caio Medeiros Pinto on [three practices for smooth platform engineering adoption](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad).
- Leo Diaz Longhi on [platform engineering with GitHub](https://www.conf42.com/DevOps_2024_Leo_Diaz_Longhi_github_platform_engineering) at Conf42 DevOps 2024.

[Watch Serg Hospodarets's talk](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering)

[Watch the talk on YouTube](https://youtu.be/g_gHnBcdov8).

## Watch the talk

[Platform Engineering: Why and How to start](https://www.conf42.com/DevOps_2023_Serg_Hospodarets_platform_engineering) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
