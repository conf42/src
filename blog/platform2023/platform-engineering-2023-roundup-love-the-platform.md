# Conf42 Platform Engineering 2023: teams have to want the platform

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/platform2023/platform-engineering-2023-roundup-love-the-platform

In short: The Conf42 Platform Engineering 2023 roundup - 12 talks on platform adoption, APIOps and ChatOps, AWS networking, service meshes, cost and incidents.

[Conf42 Platform Engineering 2023](https://www.conf42.com/platform2023) went out on September 7 with 12 talks, at a moment when platform engineering was still busy explaining how it differs from DevOps with a new logo. The answer the speakers kept giving was practical: a platform is a product, its users are other engineers, and if those engineers don't want to use it, it doesn't matter how good the Terraform is. Around that sat a solid layer of plumbing (AWS networking, service meshes, microservice calls) and the operational questions every platform team inherits: cost, observability and incidents.

Speakers came from Kong, AWS, Expedia Group, Citigroup, Silicon Valley Bank, Zuhlke Group, Mattermost, MY.GAMES, EPAM, Solo.io, Fiberplane and Coralogix.

## How do you get teams to adopt a platform?

[Caio Medeiros Pinto](https://www.conf42.com/Platform_Engineering_2023_Caio_Medeiros_Pinto_3_practices_to_ensure_a_smooth_platform_engineering_ad) of Citigroup gave the getting-started talk, built on his own experience: three practices for getting a platform team adopted, and a frank view on who needs one. In his framing, platform engineering is for medium and big companies, and the main ways it fails are lack of time and old ways of working and thinking, with adoption itself as the second big risk.

[Romano Roth](https://www.conf42.com/Platform_Engineering_2023_Romano_Roth_the_digital_factory) of Zuhlke Group zoomed out to the digital factory: the industrialisation of software development, with platform engineering as its foundation so teams can actually do DevOps at scale. His line on the human side is the one platform teams should tape to the wall: the teams need to love the platform.

## Self-service, through chat and pull requests

Two talks showed what self-service looks like when it lives in the tools people already use. [Spiros Economakis](https://www.conf42.com/Platform_Engineering_2023_Spiros_Economakis_building_a_platform_with_selfserve_powers_using_chatops_) of Mattermost described building Mattermost Cloud with a platform-as-a-product mindset, then giving engineering and non-engineering teams self-serve powers through ChatOps and GitHub bots, so people trigger platform workflows from chat without knowing what runs underneath.

Gold sponsor Kong brought the API version. [Rick Spurgeon](https://www.conf42.com/Platform_Engineering_2023_Rick_Spurgeon_apiops_amplified_ai_rapid_api_delivery) showed APIOps, DevOps and GitOps principles applied to the API lifecycle, with a chat-based AI tool (Chatblade on the command line) drafting a new API spec, Kong's declarative tooling bridging spec and config, and GitHub Actions deploying through a Kong Konnect hosted control plane. An API built by asking an API for help is a pleasingly recursive demo.

## The network under the platform

[Samuel Baruffi](https://www.conf42.com/Platform_Engineering_2023_Samuel_Baruffi_aws_networking_simplified_a_comprehensive_tour_of_key_featu) of AWS gave a clear tour of AWS networking, from regions and availability zones through VPCs, endpoints and gateways to Transit Gateway and VPC Lattice for service-to-service connectivity. [Atif Siddiqui](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) of Silicon Valley Bank built on the same pieces with a security goal: network segmentation as a zero trust tenet, opening with IBM's figure of $4.35 million for the average data breach and ending with a design of four Transit Gateway route tables (dev, QA, UAT, prod spokes) where all traffic crossing a VPC boundary is inspected.

One layer up, [Rohit Ghumare](https://www.conf42.com/Platform_Engineering_2023_Rohit_Ghumare_sidecarless_service_mesh__is_it_a_dream_or_a_reality_) of Solo.io asked whether a sidecar-less service mesh is real yet, walking through the overhead, cost and operational complexity of sidecar proxies and how Istio's ambient mode, helped by eBPF, takes them out of the pod. [Oresztesz Margaritisz](https://www.conf42.com/Platform_Engineering_2023_Oresztesz_Margaritisz_aspects_of_microservice_interactions) of EPAM explained why all those network calls are costly in the first place, through five forces: latency, availability, reliability, queuing theory and Conway's law. Some rules you can't bend; some problems turn out to be easy once you name them.

## Shipping a game without downtime

[Dmitrii Ivashchenko](https://www.conf42.com/Platform_Engineering_2023_Dmitrii_Ivashchenko_building_a_scalable_ecosystem_for_highloaded_multiplay) of MY.GAMES brought the most concrete platform of the day, the one behind a high-load multiplayer game. Automation is at the centre: TeamCity as the linchpin of CI/CD, git hooks enforcing coding standards before code leaves a laptop, a backend broken into independent services coordinated through Photon Cloud for real-time play, and a game update system built for zero downtime.

## What does the platform cost, and who pays when it breaks?

[Vaibhav Chopra](https://www.conf42.com/Platform_Engineering_2023_Vaibhav_Chopra_optimise_your_platform_cost) of Expedia Group argued for a cost culture rather than quarterly clean-ups, citing Gartner's estimate of close to $600 billion in public cloud spend for 2023 and the FinOps maturity split of 71% crawl, 25% walk and 3% run. His order of operations: cost transparency first, optimisation second, prediction and visualisation after, with compute and spot instances as the first targets.

[Nicolas Takashi](https://www.conf42.com/Platform_Engineering_2023_Nicolas_Takashi_observability_strategies_to_not_overload_engineering_teams) of Coralogix compared three ways to give teams observability without asking each engineer to instrument everything: a proxy, OpenTelemetry and eBPF. And [Ivan Merrill](https://www.conf42.com/Platform_Engineering_2023_Ivan_Merrill_incident_response_lets_do_science_instead) of Fiberplane, drawing on 15 years of monitoring in the financial sector, brought Karl Popper to incident response: stress makes on-call decisions worse, so treat hypotheses as things to falsify, borrow from safety engineering, and stop spending an hour on the wrong theory because the dashboard looked convincing.

## Thanks to the sponsors

[Kong](https://konghq.com/) and [Sleuth](https://www.sleuth.io) were the gold sponsors, with [unpack.tech](https://www.unpack.tech/) as newsletter partner, alongside media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [bpb online](https://bpbonline.com/), [Infosec Conferences](https://infosec-conferences.com), [Dev It Jobs](https://devitjobs.uk/), [Glorium Technologies](https://gloriumtech.com/) and [CodeCrafters](https://codecrafters.io/?r=2qF).

Every talk is on the [Conf42 Platform Engineering 2023 page](https://www.conf42.com/platform2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrCD1FfkoF8-6lJPzNFia-KV). The series returned a year later as [Conf42 Platform Engineering 2024](https://www.conf42.com/platform2024).
