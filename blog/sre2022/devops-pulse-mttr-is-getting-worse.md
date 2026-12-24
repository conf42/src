# Teams say MTTR is improving while their incidents get longer

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/devops-pulse-mttr-is-getting-worse

In short: Dotan Horovits (Logz.io) at Conf42 Site Reliability Engineering 2022 on the DevOps Pulse survey, where 64% of teams took over an hour to recover from incidents

Ask engineers whether they are getting better at incident recovery and most say yes; ask them how long recovery takes and the answer got worse. At Conf42 Site Reliability Engineering 2022, Dotan Horovits, Principal Developer Advocate at Logz.io, tested five common assumptions about cloud, Kubernetes and observability against Logz.io's annual DevOps Pulse survey of more than 1,000 engineers, from startups with a dozen people to enterprises with 5,000 or more.

It is a short talk, about ten minutes of numbers, and it holds up as a snapshot of where the industry stood in 2022.

## Is everybody on AWS?

Mostly. AWS grew from 66% to 71% of respondents. Google Cloud and Azure both jumped from roughly 11-12% to around 30% (32% and 29%), with Google Cloud overtaking Azure for second place. Everyone else was close to zero, with VMware the one showing some strength.

## Is everything containerised?

It is happening across company sizes. Over 50% of respondents said more than half their apps run in containers, and 30% said more than three quarters do.

## Is Kubernetes a piece of cake?

No. Respondents reported trouble across the board, led by security and by monitoring and troubleshooting, followed by networking, cluster management and storage. "Everyone's moving to containers, as we've seen, but still don't know how to manage them," Horovits said at Conf42 Site Reliability Engineering 2022.

## Are logs and metrics still enough?

Logs (about 88%) and metrics (about 80%) remain the default. The story is tracing: 48% now do some distributed tracing, up from 26% in the previous survey and 19% the year before that, and 70% of those not yet tracing plan to start within one or two years. APM, often seen as old-school, is used by 43%. The number Horovits liked most: 21% use all of the above, which he reads as a real step towards full observability built on correlated signals rather than logs alone. He also notes tracing adoption has been slower than people predicted in earlier surveys, even if it is clearly picking up.

## Are we getting better at MTTR?

Here the survey argues with itself. 68% said they are improving mean time to recovery: 14% greatly reduced it, 23% are making great strides, 31% are slowly making progress. Yet 64% reported that recovering from production incidents took more than an hour, up from 47% in the previous report. Horovits suggests the growing adoption of Kubernetes and cloud native architectures may be part of the cause. Either way, the perception gap is the most useful slide in the talk: if your team feels faster, measure it.

One more stat from the opening: the respondent pool moved from 86% male to 79% male and 15% female, which Horovits called encouraging.

## Who should watch

Engineering managers making the case for tracing or for better incident tooling, and anyone who wants a quick reality check on 2022 adoption numbers. The full report, with sections on security, data volumes, cost and team structure that the talk skips, was linked at the end.

## Related Conf42 talks

- Dave McAllister on [adding OpenTelemetry to production apps](https://www.conf42.com/Site_Reliability_Engineering_2022_Dave_McAllister_opentelemetry_production_apps), also at SRE 2022.
- Cristina Buenahora on [the four key metrics of team performance](https://www.conf42.com/Site_Reliability_Engineering_2022_Cristina_Buenahora_4_key_metrics_team_performance).
- Aliaksandr Valialkin on [why Kubernetes monitoring is difficult](https://www.conf42.com/Site_Reliability_Engineering_2022_Aliaksandr_Valialkin_kubernetes_monitoring).

[Watch Dotan Horovits's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Dotan_Horovits_devops_observability_in_2022)

[Watch the talk on YouTube](https://youtu.be/os_cJuTn8eQ).

## Watch the talk

[The State of DevOps and Observability in 2022](https://www.conf42.com/Site_Reliability_Engineering_2022_Dotan_Horovits_devops_observability_in_2022) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
