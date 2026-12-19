# Conf42 SRE 2023: the SLO is the contract, the culture is the hard part

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/conf42-sre-2023-roundup

In short: Conf42 Site Reliability Engineering 2023 roundup - 20 talks on building SLOs, SRE culture and anti-patterns, CI/CD gates, chaos training, access and GPT on logs

[Conf42 Site Reliability Engineering 2023](https://www.conf42.com/sre2023) went out on May 4, 2023 with 20 talks, in what one speaker called the year of efficiency: layoffs, budget cuts and a lot of teams asked to prove their worth. The lineup's answer had two halves. The technical half was SLOs, built step by step and treated as contracts. The other half, and the bigger one, was about people: renamed ops teams, documents nobody updates, retros where nobody speaks up.

Every talk is on the [event page](https://www.conf42.com/sre2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrBqE5ZeYNwKnI8Xrc52_aMg).

## How do you build your first SLO?

Three talks from three team sizes agreed on the method. [Ramon Medrano Llamas](https://www.conf42.com/Site_Reliability_Engineering_2023_Ramon_Medrano_Llamas_reliability_production) of Google built one from critical user journeys through SLIs, targets and alerts, with the arithmetic that every extra nine cuts the error budget by ten and costs about ten times as much. [Muhammad Jihad](https://www.conf42.com/Site_Reliability_Engineering_2023_Muhammad_Jihad_starting_slos_implementation) of SocketSpace started from the four golden signals and gave the most practical tip of the day: set the first target below where the graph already sits.

[Prathamesh Sonpatki](https://www.conf42.com/Site_Reliability_Engineering_2023_Prathamesh_Sonpatki_policies_contracts_distributed_systems) of last9.io framed an SLO as an API contract for how a service behaves at runtime, a promise that keeps business, engineering and operations in balance. [Jayaganesh Kalyanasundaram](https://www.conf42.com/Site_Reliability_Engineering_2023_Jayaganesh_Kalyanasundaram_product_management) of Google showed what a dedicated product manager does for an SRE team, including a rollback SLO that started at 40% and the error budget negotiations that made it survivable.

## Which numbers should wake you up?

[Gonzalo Maldonado](https://www.conf42.com/Site_Reliability_Engineering_2023_Gonzalo_Maldonado_incidents_align_platform_product_engineering) of FireHydrant argued for business value proxy metrics, such as the ratio of logins to dashboard loads, so on-call can tell at 2am whether an incident is actually hurting the business before reading a single log. [Emily Arnott](https://www.conf42.com/Site_Reliability_Engineering_2023_Emily_Arnott_new_reliability) of Blameless widened the definition of reliability to product health, customer happiness and sociotechnical resilience, which puts the people fixing the outage inside the metric.

[Mandeep Ubhi](https://www.conf42.com/Site_Reliability_Engineering_2023_Mandeep_Ubhi_bell_chaotic_cat) of DevSRE.org noted that a deploys-per-day target has no finish line until an SLO draws one, and [Fabio Alves](https://www.conf42.com/Site_Reliability_Engineering_2023_Fabio_Alves_improve_efficiency_crises_time) of FIAP made the efficiency-year case directly: well-defined SLOs save money, another dashboard does not.

## Renaming ops to SRE changes the door sign

The culture track was the busiest. [Ricardo Castro](https://www.conf42.com/Site_Reliability_Engineering_2023_Ricardo_Castro_antipattern_roadblocks_rebranding_operations_team) of FanDuel/Blip.pt took apart the most common anti-pattern, rebranding an operations team as SRE while tools and processes stay put. [Saurabh Bangad](https://www.conf42.com/Site_Reliability_Engineering_2023_Saurabh_Bangad_divided_responsibilities_united_devops__cultures) of Google looked at enterprises where compliance splits teams by duty, and how to keep them from splitting on goals, metrics and change management too.

[Florian Hoeppner, Marco Torre and Alexander Schaper](https://www.conf42.com/Site_Reliability_Engineering_2023_Florian_Hoeppner_Marco_Torre_Alexander_Schaper_open_communication) of Accenture showed that psychological safety in SRE retros can be measured, and that it drops fast. [Yury Nino](https://www.conf42.com/Site_Reliability_Engineering_2023_Yury_Nino_avoiding_dead_documents) of Google listed the documents an SRE team needs across a service's life and the one habit that keeps them alive: make docs part of code review. [Cam Beaudoin](https://www.conf42.com/Site_Reliability_Engineering_2023_Cam_Beaudoin_disability_inclusion_revolution) of Accelerated Accessibility argued that accessibility programmes fail on two things, attitude and expertise, and that fixing both pays off for the business.

## The pipeline is where changes travel

[Safeer CM](https://www.conf42.com/Site_Reliability_Engineering_2023_Safeer_CM_Garima_Bajpai_cicd_sre_devops_overlay) of Flipkart and the CD Foundation, with Garima Bajpai of Crowdbyte Solutions, made the point that every SRE practice is a change, and CI/CD is the road changes take, so it is the natural overlay between SRE and DevOps. [Craig Risi](https://www.conf42.com/Site_Reliability_Engineering_2023_Craig_Risi_automated_quality_gates_ci_pipelines) of REPL Group, part of Accenture, treated automated quality gates as a speed feature: a pipeline that can say no fast lets everyone else move faster.

## Practice, access and a first look at GPT

[Chandra Dixit](https://www.conf42.com/Site_Reliability_Engineering_2023_Chandra_Dixit_chaos_engineering_enablement) of HCL Cloud Native Labs described turning chaos experiments into a training path for more than 1,000 SREs, from pod deletes to GitOps workflows. [Jhonnatan Gil Chaves](https://www.conf42.com/Site_Reliability_Engineering_2023_Jhonnatan_Gil_Chaves_observability_strongest_muscle) of Globant called observability the strongest SRE muscle and built it in a demo with cAdvisor, Prometheus and Grafana.

Gold sponsor Teleport sent [Travis Rodgers](https://www.conf42.com/Site_Reliability_Engineering_2023_Travis_Rodgers_automated_justintime_access_requests), who described an ideal state of least privilege for everyone, with elevated access granted just in time through automated requests instead of standing privileged users, and showed it with the open-source Teleport. [Trista Pan](https://www.conf42.com/Site_Reliability_Engineering_2023_Trista_Pan_achieve_scalability_availability_database_infrastructur) of SphereEx turned an existing PostgreSQL or MySQL into a sharded, highly available database on Kubernetes with ShardingSphere.

[Clay Langston](https://www.conf42.com/Site_Reliability_Engineering_2023_Clay_Langston_gpt_monitoring_logging_systems) of oak9 offered an early glimpse of what came next for the whole industry: few-shot prompts that summarise raw Azure AD log events, GPT-drafted regexes and a Kibana plugin, so the analyst reads a sentence instead of a JSON blob.

## Sponsors and what came next

Thanks to gold sponsor [Teleport](https://goteleport.com/), silver sponsor [SREday](https://www.sreday.com/), startup sponsor [Steadybit](https://steadybit.com/), newsletter partner [unpack.tech](https://www.unpack.tech/), and media partners including [Kube Careers](https://kube.careers/), [Manning](https://www.manning.com) and [Packt](https://www.packtpub.com/).

The series returned as [Conf42 SRE 2024](https://www.conf42.com/sre2024) on May 9, 2024. The error budgets, as ever, were spent by March.
