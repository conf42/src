# IT performance is a boulder you push forever, and why that is fine

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/prompt2024/it-performance-sisyphean-never-done

In short: Ravitej Veeramachaneni (Oracle) at Conf42 Prompt Engineering 2024 on why IT performance problems never stay solved, and what to do about it

Every engineer has restarted a database, watched the slowness disappear, and closed the ticket without ever learning why. Ravitej Veeramachaneni, Principal Software Engineer at Oracle, built his Conf42 Prompt Engineering 2024 talk around that experience: performance is a Sisyphean task, and the job is to manage it well rather than to finish it.

He presents the talk as a Sisyphean struggle with performance issues, a reflective tour of why they persist. The AI and prompt engineering angle in the title shows up only as machine-learning monitoring and future research, so expect a conceptual talk, not prompts or code.

## Why doesn't performance ever stay fixed?

His opening claim is about users, not systems. Ravitej Veeramachaneni said at Conf42 Prompt Engineering 2024: "There's no such thing as, as users being completely satisfied with performance." Even an unchanged system loses ground, because a competitor ships something faster, or because what counted as acceptable a year ago now feels slow. His example is the phone: each generation is only marginally faster than the last, yet a ten-year-old handset cannot run today's apps. Real-time video at 4K and 8K raises the bar again for compute.

Then there is business impact. For a Google or an X, a few minutes of downtime costs millions of dollars, which is why performance work never runs out of budget justification.

## Complexity hides the root cause

The technical core is the complexity conundrum. Modern systems mix cloud infrastructure, microservices and IoT devices, and every integration is a new place for a bottleneck. A delay in one microservice's data processing cascades through the whole application; a slow database drags down every report built on it.

The restart problem is the honest bit. You restart, the issue goes away, the logs tell you little, and the bug is hard to reproduce. With every component bringing its own performance characteristics, isolating the root cause becomes the expensive part of the job. Anyone who has been on call recognises this, and few talks admit it so plainly.

## Humans, budgets and trade-offs

Three non-technical forces get their own sections. Code and configuration: inefficient algorithms and misconfigurations are still a leading cause, and skill levels vary across teams, so product quality varies with them. User behaviour: a launch or a promotional event sends traffic a system was never designed for, and unexpected data growth creates strain nobody planned. His YouTube view counter example, outgrown by a handful of videos, illustrates how growth breaks assumptions even when it is not strictly a performance bug.

Budgets come next: limited hardware, licences and skilled people force choices such as upgrading server capacity versus funding cyber security. And fixes have side effects. He has seen this often: "You fix one area of the code and break something else." His example is a new database connector that an integrated system does not support, so a performance upgrade becomes an integration outage. Speed versus data consistency, and extra authentication layers that add response time, are the trade-offs he names.

## Where does AI fit?

The solutions section lists machine-learning anomaly detection that warns before users notice, AI-driven root cause analysis, distributed tracing, chaos engineering, autoscaling and DevOps practices. His future-research list goes further: context-aware predictive models on big data, autonomous systems that configure and allocate resources in real time (he notes we do not have that today), human and AI collaboration in troubleshooting, and standardised metrics, such as industry-wide latency benchmarks, so environments can be compared.

## What it means for the people doing the work

The most practical advice is about skills. Move from reactive troubleshooting to predictive management. Developers should understand the DevOps side, and DevOps engineers should be able to read code and tell bad from good. Above all, explain performance in business terms to non-technical stakeholders: an oil and gas company will fund IT work once it sees what slowness costs the business.

## Who should watch

Early and mid-career engineers who want a framework for why performance work keeps coming back, and leads who need words for budget conversations. Skip it if you want benchmarks, tooling demos or prompt engineering.

## Related Conf42 talks

- Indika Wimalasuriya on [AIOps for resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws) at Conf42 DevSecOps 2024.
- Sarah Morgan on [observability vs performance monitoring](https://www.conf42.com/DevOps_2023_Sarah_Morgan_observability_vs_performance_monitoring) at Conf42 DevOps 2023.
- Vaishali Mahavratayajula on [distributed systems performance](https://www.conf42.com/Cloud_Native_2026_Vaishali_Mahavratayajula_distributed_systems_performance) at Conf42 Cloud Native 2026.

[Watch Ravitej Veeramachaneni's talk](https://www.conf42.com/Prompt_Engineering_2024_Ravitej_Veeramachaneni_performance_ai_it)

[Watch the talk on YouTube](https://youtu.be/BSUVXqIM-Hw).

## Watch the talk

[Optimizing IT Performance in Complex Systems: The Role of AI and Prompt Engineering](https://www.conf42.com/Prompt_Engineering_2024_Ravitej_Veeramachaneni_performance_ai_it) at Conf42 Prompt Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
