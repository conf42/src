# Kubernetes is a foundation, not a platform

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/cloud2023/syntasso-kubernetes-is-not-your-platform

In short: Abby Bangser (Syntasso) at Conf42 Cloud Native 2023 on why platforms are experiences rather than tools, and why Kubernetes alone is not yours.

You can install Prometheus, Grafana, Cert Manager and half the CNCF projects with a Helm chart, and still not have a platform. At Conf42 Cloud Native 2023, Abby Bangser, Principal Engineer at Syntasso, made the case that Kubernetes is an excellent foundation for a platform and a poor substitute for one, and that the difference is the experience your teams get on top of it.

It is also a short, mildly exasperated talk about buzzwords, which is the best way in.

## Is platform engineering just a buzzword?

Abby opens by admitting the risk. In her words: "We're really in buzzword territory here". Her checklist for spotting it will be familiar: new job titles with no change in the actual role, vendors buying search terms for tools that already existed, state-of-the-industry reports, and a Gartner report (the one on platform engineering, published at the end of 2022).

Her argument is that the buzzword hides a real, nuanced improvement. Teams have been accelerating delivery for a decade (continuous delivery, lean experiments, cloud servers in minutes instead of weeks) and have used platforms for a long time: Heroku went public in 2009. What the Gartner definition adds, she says, is self-service: access to capability without owning how it is done.

## What does a platform actually include?

Heroku gave application teams that access, but only for a thin slice of what an organisation needs. Real organisations also manage incidents, test environments, customer support, compliance, and onboarding and offboarding of users and staff. Abby points to Evan Bottcher's definition on Martin Fowler's website: self-service APIs and tools, but also services, knowledge and support, run as an internal product.

## Why isn't Kubernetes your platform?

Kubernetes arrived just as organisations wanted to build that broader offering themselves, and it delivered: RBAC, services and endpoints as primitives, CRDs for whatever is missing, operators and Helm charts for complex applications, and a place to host a portal such as Backstage. Abby happily grants all of that, and uses a children's book to make the point that it is still not the thing itself: "no, Kubernetes is not your platform."

The catch is the stitching. Every primitive needs engineering to become an offering your teams can request, and that stitching is platform engineering. Her complaint is that platform engineers are often asked to do it from bare metal: nobody expects software engineers to write applications without frameworks, yet platform teams are handed Bash scripts and a cluster.

## Where does Syntasso fit in?

This is a sponsored talk and the product arrives in the last third: Abby is on the team building Kratix, an open source framework for designing as-a-service offerings across one or many Kubernetes clusters, SaaS products such as Heroku, and on-prem hardware. You define the interface (what users can choose, what they must provide, such as a test environment's lifetime or the type of persistence) and how a request is fulfilled. She says it works with tools like Backstage for the portal and Crossplane for public cloud resources.

## Who should watch

Platform teams that have a working cluster and a pile of Helm charts and want a way to describe what they offer. Engineering leaders who keep hearing "platform" in meetings and want the substance behind it will also get something. If you want a demo, this isn't it; it's a position talk, about 20 minutes, with the framework as the closing recommendation.

Related Conf42 talks: [Forget Developer Platforms, Think Developer Productivity!](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) by Christian Denich and Robert Hoffmann (AWS), [Embracing Platformless](https://www.conf42.com/Cloud_Native_2024_Asanka_Abeysinghe_embracing_platformless_engineering) by Asanka Abeysinghe (WSO2), and [3 Practices to ensure a smooth Platform Engineering](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad) by Caio Medeiros Pinto (Citigroup).

[Watch Abby Bangser's talk](https://www.conf42.com/Cloud_Native_2023_Abby_Bangser_platforms_tools_experiences_kubernetes_foundation) from [Conf42 Cloud Native 2023](https://www.conf42.com/cloud2023).

## From Syntasso

Abby points viewers to the Kratix docs and quick start, and to the Syntasso blog for posts on working with Backstage and Crossplane.

- Syntasso: [syntasso.io](https://www.syntasso.io/)
- Kratix: [kratix.io](https://kratix.io/)
- Syntasso blog: [syntasso.io/blog](https://www.syntasso.io/blog)

[Watch the talk on YouTube](https://youtu.be/wS7XXXFO5_s).

## Watch the talk

[Platforms aren't tools, they are experiences. And Kubernetes isn’t a platform, it’s a foundation](https://www.conf42.com/Cloud_Native_2023_Abby_Bangser_platforms_tools_experiences_kubernetes_foundation) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
