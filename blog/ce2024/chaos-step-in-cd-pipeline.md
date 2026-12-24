# A resilience score of 66 should roll back your deploy

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/chaos-step-in-cd-pipeline

In short: Saranya Jena and Sarthak Jain (Harness) at Conf42 Chaos Engineering 2024 on adding a chaos step with a resilience-score gate to CD pipelines

Most CD pipelines check that a deployment came up. Fewer check that it can take a hit. At Conf42 Chaos Engineering 2024, Saranya Jena and Sarthak Jain, senior software developers at Harness and maintainers of the open source LitmusChaos project, show how to add a chaos step to a deployment pipeline: inject a fault after rollout, score how the application held up, and roll back automatically when the score falls below what you expected.

The talk is half argument, half demo, and the demo is the reason to watch: you see the gate fail and the rollback fire.

## Why put chaos in the pipeline at all?

Sarthak Jain opens with the numbers on his slides: the Gartner IT Key Metrics Data report puts the average cost of downtime at around $5,600 per minute, and according to Zendesk, 39% of customers avoid a product or service after a bad experience. The fixes are a more resilient system and a better MTTR, and chaos in CD automates the work towards both.

He gives five reasons for a pipeline chaos step: early issue detection (a component that goes unresponsive under load is cheaper to fix in QA), enhanced resilience, improved incident response, continuous validation, and wider adoption of chaos in teams that are still nervous about it.

Continuous validation is his favourite, with the line of the talk: "practicing chaos engineering once or twice and thinking your application is resilient is like hitting the gym on a new year and thinking that you will be fit for the rest of the year," Sarthak Jain said at Conf42 Chaos Engineering 2024. For teams that still fear chaos will disrupt things, his advice is to start with simple experiments in the pipeline and let the results do the convincing.

## What does the pipeline look like?

Saranya Jena's demo uses a microservices shopping app with cart, checkout and currency converter services. The Harness CD pipeline has four parts:

1. **Rollout deployment.**
2. **Observe deployment**: check the app is healthy, or roll back. (In the demo it is just a short sleep; in real life, your own commands.)
3. **Chaos step**: a pod CPU hog experiment that loads the CPU in the target cluster and namespace where the app runs.
4. **Failure strategy**: what happens when the chaos step fails.

## How is the expected resilience score chosen?

The chaos step carries an expected resilience score, the minimum the application must reach for the step to pass. It is the pipeline version of the steady-state hypothesis: define healthy, inject a fault, check the SLOs. To pick the number, look at the last resilience scores of previous runs (in her list, one experiment scored 100 and a Lambda function timeout experiment 50%) and refine it as more runs come in.

The score comes from probes. In the passing run she opens, three probes (a cart service availability check, a website latency check and a pod status check) all pass, for a score of 100 against an expected 90.

## What happens when it fails?

The failing run is the good bit: expected score 90, actual 66. The chaos step fails, the failure strategy kicks in, the rollback runs, and a post-rollback health check confirms the previous deployment is healthy.

Rollback is one option in the step's advanced settings. Others include manual intervention after a timeout, ignore, abort, retry and mark as success. Her guidance: in QA you might just ignore or mark as success; in production, roll back to a safe deployment. Steps can also run in parallel or in series, so you can stack several chaos experiments.

## Does it only work in Harness?

The demo uses Harness Chaos Engineering with Harness CD natively, but the APIs are available for external pipelines, and she shows the same deploy, chaos step and rollback sequence running in GitLab. Pipelines can also be triggered by a webhook instead of by hand; her example fires on a cart service deployment change.

## Who should watch?

DevOps and platform engineers who own a CD pipeline and want a first, low-risk place to put chaos, and teams already using LitmusChaos or Harness who want to see the resilience-score gate in practice. It is a vendor demo, presented by maintainers of the open source project underneath it.

## Related Conf42 talks

- Neelanjan Manna and Sayan Mondal (Harness) on [plug-and-play chaos validation with resilience probes](https://www.conf42.com/Chaos_Engineering_2024_Neelanjan_Manna_Sayan_Mondal_chaos_validation_resilience_probes), at the same event.
- Akram Riahi on [chaos engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins) at Conf42 Chaos Engineering 2022.
- Matthew Schillerstrom on [chaos engineering plus feature flags](https://www.conf42.com/Chaos_Engineering_2024_Matthew_Schillerstrom_feature_flags_reliability_agile_response), at the same event.

[Watch Saranya Jena and Sarthak Jain's talk](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines)

[Watch the talk on YouTube](https://youtu.be/E7olMKjETFY).

## Watch the talk

[Embracing Resilience: Unleashing the Power of Chaos Engineering in CD Pipelines](https://www.conf42.com/Chaos_Engineering_2024_Saranya_Jena_Sarthak_Jain_embracing_resilience_power_cd_pipelines) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
