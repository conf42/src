# Conf42 Chaos Engineering 2023: chaos moves left, into the pipeline

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ce2023/chaos-2023-roundup-shift-left-and-shed-load

In short: Conf42 Chaos Engineering 2023 roundup: chaos in load tests and CI, AWS FIS and Azure Chaos Studio, load shedding, pod security and the docs that hold it together

Conf42 Chaos Engineering 2023 ran online on February 16, 2023, with 16 talks. Three years after the first Conf42 asked organisations to want to know how they break, this edition took that for granted and asked a more practical question: how early can you find out? Talk after talk moved fault injection out of the brave Friday-afternoon game day and into load tests, CI/CD pipelines and pre-production environments, with the managed services from AWS and Azure making it a checkbox rather than a project. The rest of the day dealt with what happens when the experiment fails for real: overload, insecure pods, and the documents nobody wrote.

Every talk is on the [Conf42 Chaos Engineering 2023 event page](https://www.conf42.com/ce2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrDOpah7LmMK1w7uIA3N3OCG).

## Can chaos testing shift left?

[Pablo Chacin](https://www.conf42.com/Chaos_Engineering_2023_Pablo_Chacin_shifting_left_chaos_testing), technical lead for chaos engineering at Grafana Labs / k6, opened with the sceptic's question: does testing known faults in a controlled environment improve reliability, or just create false confidence? His answer was to reuse what teams already have. A k6 load test, plus the xk6-disruptor extension, becomes a chaos test: the disruptor installs an agent in the target pods and injects latency or errors (10% of requests returning a 500 in his demo) while the frontend stays the system under test.

[Benjamin Wilms](https://www.conf42.com/Chaos_Engineering_2023_Benjamin_Wilms_reliability_uncertainty), co-founder and CEO of Steadybit, made the same point from the other side: happy-path testing is not enough, so test under real conditions, as early as possible, and he ran his experiment in a pre-production environment. [Uma Mukkara](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience), head of chaos engineering at Harness and co-founder of LitmusChaos, named the idea continuous resilience: chaos experiments in every pipeline stage, shared between teams through chaos hubs, driven as much by developer productivity as by outage counts. [Vipin Jain](https://www.conf42.com/Chaos_Engineering_2023_Vipin_Jain_vaccinate_your_software_immunity) of Metacube Software framed it as a vaccine: inject a small, controlled harm so the system builds immunity, with a hypothesis built around a steady state.

## Who does the breaking for you?

The cloud providers came with managed tools. [Samuel Baruffi](https://www.conf42.com/Chaos_Engineering_2023_Samuel_Baruffi_cloud_aws_fault_injection_simulator_fis), [Shirisha Vivekanand](https://www.conf42.com/Chaos_Engineering_2023_Shirisha_Vivekanand_building_resilience) and [Narender Gakka](https://www.conf42.com/Chaos_Engineering_2023_Narender_Gakka_building_confidence_aws), all of AWS, covered AWS Fault Injection Simulator from three angles: chaos engineering as a fully managed service, blast radius and monitoring, and the case that chaos is about operational readiness rather than blowing up production. Without good observability and alarms, Samuel Baruffi warned, a failure leaves you without the data to understand it.

[Ravi Bellam, Chris Ashton and Rohith Gundreddy](https://www.conf42.com/Chaos_Engineering_2023_Ravi_Bellam_Chris_Ashton__Rohith_Gundreddy_certificate_outages_resilient_dist) showed how Microsoft shifts left with Azure Chaos Studio: service-direct faults that need no agent, chaos in the CI/CD pipeline against pre-production, and a set of nominal and disaster scenario standards per stack. [Jintao Zhang](https://www.conf42.com/Chaos_Engineering_2023_Jintao_Zhang_building_robust_apache_apisix_ingress_controller_litmus_chaos) of API7.AI showed the open source route, using LitmusChaos to harden the Apache APISIX Ingress controller.

## What happens when the load wins?

[Tanveer Gill](https://www.conf42.com/Chaos_Engineering_2023_Tanveer_Gill_graceful_degradation_everything_goes_wrong), CTO of FluxNinja, took apart the most common reliability plan, which is to add instances. Using Pokémon Go's migration to Google Cloud Load Balancer as his case study, he argued "auto scaling is not a complete solution on its own, but rather a piece in the larger load management puzzle," as Tanveer Gill said at Conf42 Chaos Engineering 2023. Autoscaling reacts slowly; prioritised load shedding and adaptive concurrency limits, which his team's Aperture provides, keep the critical requests alive while the rest wait.

Two talks looked at systems that must survive their own success. [Riteek Srivastava](https://www.conf42.com/Chaos_Engineering_2023_Riteek_Srivastava_ab_testing_platform_at_scale) of Gojek Tech told how their A/B testing platform grew from about 100k requests per minute at the end of 2019 to 2 million at the end of 2022, and why a sidecar on the client servers ended up carrying it. [Shay Lin](https://www.conf42.com/Chaos_Engineering_2023_Shay_Lin_streaming_aggregation_cloud_scale_telemetry) of Confluent covered the telemetry underneath any experiment: Kafka broker reliability and streaming aggregation, where the partition strategy has to match how you aggregate.

## Is your cluster one pod from disaster?

[Chris Nesbitt-Smith](https://www.conf42.com/Chaos_Engineering_2023_Chris_NesbittSmith_pod_security_policy), consultant with UK Government, used the deprecation of PodSecurityPolicy (deprecated in Kubernetes 1.21, removed in 1.25) to show how much a vanilla Debian image can do in a permissive cluster. Leave one control open and "one bad pod away from losing absolutely everything that you own" is the result, as Chris Nesbitt-Smith said at Conf42 Chaos Engineering 2023. His warning on the replacements: a cluster-enforced policy alone guarantees no real security.

## The humans, the estimates and the paperwork

The lessons-learned track kept the people in view. [Yury Nino](https://www.conf42.com/Chaos_Engineering_2023_Yury_Nino_documents_matter) of Google argued that chaos experiments lack a documentation framework and proposed one: team charters, production readiness reviews and technical designs before the chaos, playbooks during, postmortems and reliability reports after. [Tomasz Manugiewicz](https://www.conf42.com/Chaos_Engineering_2023_Tomasz_Manugiewicz_trust_driven_development_devops_transformation_practice) of Grand Parade / William Hill described trust-driven development, with its cognitive and emotional sides, as the real engine of a DevOps transformation. [Grzegorz Niczyporuk](https://www.conf42.com/Chaos_Engineering_2023_Grzegorz_Niczyporuk_test_estimation_fortuneteller) of Swing Development opened his talk on test estimation with the statistic that 56% of Poles use fortune tellers, then explained why QA should estimate anyway, and what to factor in.

## Sponsors

Thanks to gold sponsors [Teleport](https://goteleport.com/) and [k6](https://k6.io/), silver sponsors [Harness](https://www.harness.io/) and [Metacube](https://europe.metacube.com/#home), and startup sponsor [Steadybit](https://steadybit.com/); k6, Harness, Metacube and Steadybit also had speakers on the programme. Media partners [Manning Publications](https://www.manning.com), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com), [bpb online](https://bpbonline.com/), [Forte Group](https://fortegrp.com/), [80 Level](https://80.lv) and [Dev It Jobs](https://devitjobs.uk/) helped spread the word.

The series continued with [Conf42 Chaos Engineering 2024](https://www.conf42.com/ce2024). Bring your hypothesis, and write it down first.
