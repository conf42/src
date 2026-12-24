# Webiny wants to be the missing application layer of serverless

Conf42 Blog, 2026-12-24. https://www.conf42.com/blog/oss2020/webiny-serverless-application-layer

In short: Sven Al Hamad (Webiny) at Conf42 Open Source Showcase 2020 on Webiny, an open-source framework and app set that fills the serverless application layer

Serverless saves you from running infrastructure, and then many teams spend the savings building their own tooling. At Conf42 Open Source Showcase 2020, [Sven Al Hamad](https://www.conf42.com/Open_Source_Showcase_2020_Sven_Al_Hamad_fastapi_webframework), founder of Webiny, pitched the open-source project as the layer that was missing: not another deployment or monitoring tool, but a framework and set of ready-made apps for building the application itself.

It is a founder's overview of his own project, so read it as a product tour. It is also a useful snapshot of what made serverless hard to adopt in 2020.

## What actually stops teams from going serverless?

Al Hamad leans on an O'Reilly survey of organisations to frame the problem. Those that hadn't adopted serverless listed security concerns first, and he traces that to the fear of the unknown and a lack of experience: you can't secure something you don't understand. Those that had adopted it struggled with educating the rest of their staff, vendor lock-in, and testing and debugging requests that hop across many services.

The one that sets up his pitch: most organisations built serverless apps with custom tooling. "But what you've saved there you're going to usually removes here," Sven Al Hamad said at Conf42 Open Source Showcase 2020, meaning the time serverless saves on infrastructure gets spent again on home-made tooling.

He does give the upside its due. No servers to manage, paying only for what you use, and enterprises reporting bills cut by half and in some cases by up to 80%.

## Where does Webiny sit in the stack?

His diagram has three layers. Clouds at the bottom (AWS, GCP, Azure). Then deployment and monitoring tools such as the Serverless Framework, AWS CloudFormation or Lumigo, which orchestrate and observe but don't help you write the app. Webiny sits on top, in the application layer.

The 2020 stack is JavaScript throughout: Node on the backend, React on the frontend, a GraphQL API layer, and MongoDB Atlas as the database behind an abstraction layer, with DynamoDB next on the list. It ran on AWS, with GCP and Azure planned. It is MIT-licensed.

## What comes in the box?

The framework is the core: a CLI that deploys to serverless infrastructure with multiple environments, and a GraphQL layer built on Apollo Federation, where each microservice exposes its own schema and they merge into a single endpoint. Routing, server-side rendering, access control and CI/CD support come with it. His argument is that these behave differently on serverless than on a VM or a container, which is why teams underestimate them.

The admin UI is made of reusable React components, and every piece of it, down to the menu and the logo, is a plugin you can swap or turn off. He notes, deadpan, that the most important feature is dark mode.

Then the apps: a page builder where you drag and drop React components (so business logic and dashboards, not static HTML), a form builder with triggers, webhooks and exports, a file manager with thumbnails and an in-browser image editor, and a GraphQL headless CMS with content modelling, multiple languages and environment aliases. All of it scales on serverless, and if it sits idle, "you won't pay a dime for it."

## Who should watch

Teams weighing serverless for a full-stack JavaScript app who would rather start from a framework than wire up their own tooling. It's a short overview with screenshots, not a build-along, so expect breadth rather than depth.

## Related Conf42 talks

- Efi Merdler-Kravitz on [CI/CD in the serverless era](https://www.conf42.com/Cloud_Native_2021_Efi_MerdlerKravitz_cicd_serverless) at Conf42 Cloud Native 2021.
- Aviad Mor on [observability across serverless asynchronous managed services](https://www.conf42.com/Cloud_Native_2021_Aviad_Mor_observability_serverless_asynchronous_managed_services) at Conf42 Cloud Native 2021.
- Jorge Fonseca on [global active-active serverless](https://www.conf42.com/Cloud_Native_2021_Jorge_Fonseca_global_activeactive_serverless) at Conf42 Cloud Native 2021.

[Watch the talk on YouTube](https://youtu.be/jMPbo7rkKbA).

## Watch the talk

[Webiny - your open-source foundation for building serverless full-stack applications](https://www.conf42.com/Open_Source_Showcase_2020_Sven_Al_Hamad_fastapi_webframework) at Conf42 Open Source Showcase 2020.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
