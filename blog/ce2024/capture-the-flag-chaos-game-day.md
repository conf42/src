# Electrolux turned chaos engineering into capture the flag

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/capture-the-flag-chaos-game-day

In short: Long Zhang and Kristina Kondrashevich (Electrolux) at Conf42 Chaos Engineering 2024 on a capture-the-flag chaos game day and chaos built into a Backstage IDP

The best way to get developers into an observability tool is to hide something in it and award points for finding it. Long Zhang, Senior SRE at Electrolux, and Kristina Kondrashevich, Product Manager for SRE products, showed at [Conf42 Chaos Engineering 2024](https://www.conf42.com/Chaos_Engineering_2024_Long_Zhang_Kristina_Kondrashevich_organization_fun_continuous) how they ran a capture-the-flag chaos game day for 41 developers, and how they then built chaos experiments into their internal developer platform so it does not depend on one big event.

## What problem were they solving?

Electrolux makes connected ovens, fridges, vacuum cleaners and dishwashers, launched in over 60 countries. A new developer meets two connectivity clouds, mostly on AWS but with services on Azure, IBM and Google Cloud, and every team had its own monitoring tool. During incidents the SRE team had to dig through all of them to find a root cause.

Kristina's first step was not chaos at all: move every team onto one observability platform, Datadog, for end-to-end tracing from appliance to cloud to app. Teams onboarded one by one, and usage varied wildly; some only ever searched logs. A scoreboard of which teams used which features turned out to be the first piece of gamification, as people started asking how to earn all the stars. Kristina notes that when you change something in an organisation, you cannot expect everyone to adapt quickly.

## How do you run a chaos game day as capture the flag?

Long, who holds a PhD in software reliability and was speaking at Conf42 for the third time, took the idea from security. The game ran in staging, because the first one was about learning, not production resilience. "We think everything can be a flag, for example, the piece of logs, name of metrics or the method that raises exception, et cetera," Long Zhang said at Conf42 Chaos Engineering 2024.

Each experiment follows the same flow. The SRE team plants the flag by injecting a fault, releases instructions written as an end-user complaint, later releases a hint (finding the flag before the hint scores higher), then closes it. One example: a user tries to load an appliance profile by its ID and gets a 404; find the name of the method that raised the error in the trace.

His experiment design tips:

- Start from the goal. Here it was infrastructure knowledge and troubleshooting on one platform, so every experiment produced something observable: error logs, odd metrics, broken traces.
- Inject at any level, report from the user's side. Database latency or a microservice exception both arrive as a ticket that says the app cannot change the fridge temperature, just like a real support escalation.
- Don't write your own tooling. AWS Fault Injection Simulator and LitmusChaos already exist.

## Did it work?

The numbers: 41 developers from 12 teams in four countries, seven experiments and 181 submissions, which was more than the team could comfortably review by hand. The game also turned up real resilience issues nobody had injected. One developer whose team lost because their mobile app sent no logs or metrics went back and set up real user monitoring in Datadog; other teams added monitors and alerts.

Incidents dropped by 33% afterwards. Long is careful that the game days are not the only cause, since they also reworked incident management, but the SRE team now sees game days as a way to hand operational responsibilities to developers.

## From game day to platform feature

The catch was effort: manual experiment design, manual review of flags, internal trials and event logistics. So the next step puts chaos into the platform. Electrolux's internal developer platform, built about two years earlier, runs on Backstage with Terraform templates the SRE team defines for EKS, databases and other resources. The first version added a chaos button to resources such as a microservice on Kubernetes: pick a fault model, set the latency or error type, choose an environment, and write down your hypothesis to compare against what the observability platform shows.

To scale, they adopted the LitmusChaos Backstage plugin with LitmusChaos 3.0, which brings multi-tenancy and fault models at the cloud provider and Kubernetes levels. Next on the list: multi-level, automated experiments and a closed feedback loop between the platform and observability.

## Who should watch

SRE and platform teams who have bought an observability tool nobody uses well, and anyone planning their first game day. The capture-the-flag format and the hint-for-points trick are easy to copy.

## Related Conf42 talks

- Gabor Gerencser on [chaos engineering war games at Vodafone UK](https://www.conf42.com/Chaos_Engineering_2024_Gabor_Gerencser_war_games), from the same event.
- Long Zhang and Vladimir Shcherbinin on [connectivity infrastructure engineering](https://www.conf42.com/Platform_Engineering_2024_Long_Zhang_Vladimir_Shcherbinin_connectivity_infrastructure_engineering) at Conf42 Platform Engineering 2024.
- Uma Mukkara on [continuous resilience](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience) at Conf42 Chaos Engineering 2023.

[Watch the talk on YouTube](https://youtu.be/_fc0ww_dVE8).

## Watch the talk

[Bring Chaos Engineering to Your Organization in a Fun and Continuous Way](https://www.conf42.com/Chaos_Engineering_2024_Long_Zhang_Kristina_Kondrashevich_organization_fun_continuous) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
