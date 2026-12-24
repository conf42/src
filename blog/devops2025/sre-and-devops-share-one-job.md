# In most large orgs, SRE and DevOps are one job wearing two badges

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/sre-and-devops-share-one-job

In short: Nagarjuna Malladi of Oracle at Conf42 DevOps 2025 maps where SRE and DevOps meet: observability, capacity planning, automation and AI-assisted remediation.

If you build the pipeline, you will probably end up watching what it deploys. At Conf42 DevOps 2025, Nagarjuna Malladi, principal SRE at Oracle, argued that in large organisations the DevOps and SRE roles have already merged in practice, and that resilience comes from treating them as one loop: deploy, observe, plan capacity, automate the fix, repeat.

This is an overview talk. It covers a lot of ground at survey depth, and its value is in the war stories Nagarjuna hangs on each slide rather than in any single technique.

## One engineer, both halves of the loop

His starting example is his own time at Cisco on the DNA Center networking side. He wrote the Jenkins pipelines, deployed to virtual machines and AWS, and then had to go back and check CPU, memory and disk to see how the deployment was behaving. For internal customers in a big company, he estimates, you end up doing both the DevOps side and the SRE side in nearly every case.

The glue between those halves is ticketing and chat-driven alerting. Nobody can log into a thousand servers to look for an error, so the system has to raise the ticket and post to Slack or Webex, and changes move from lower to higher environments in a controlled way.

## Prometheus finds it, Grafana tells someone

The observability section is the most hands-on part. Nagarjuna's pitch for Prometheus is its exporters: URL checks, certificate expiry dates, system and network performance, Linux and Windows services, all through the same model. Grafana then visualises it and sends alerts straight to Slack, Webex, email or a ticketing system.

He ties the same stack to the question every finance team asks: why is storage growing, why is CPU scaling, what does it cost, and can anything be reused? Capacity planning, in his framing, is cost management with graphs. For logs he lists the ELK stack, Splunk and OpenSearch, whatever your company already runs.

## Restart the database before you page the human

The AI and automation slides are where the examples get concrete. One is a hypothetical retailer with a hundred stores in Texas, all monitored from a Dallas hub. If a router in Houston drops, someone drives or flies there while the store is closed, or a monitored, automated fleet lets the operator push a firmware update remotely with no downtime.

Another is a full database taking down healthcare trials. His suggested first response is automated: restart the database, capture the error messages into a separate log for later debugging, or tune it and trim unwanted logs before it fills up. That is the shape of most good auto-remediation: a safe first step, plus enough evidence for a human to find the real cause later.

## Every industry has its own definition of down

Nagarjuna spends time on why requirements differ by sector. Healthcare has strict protocols. Banking lives and dies by security. Retail has Black Friday, and his MacBook test: if checkout takes five or ten minutes, would you still buy it? The SLO you pick has to come from that context, not from a template.

His closing advice is cultural more than technical: whatever your role, from developer to sales, think like an SRE and chase the root cause instead of the quick fix.

## Who should watch

Developers and ops engineers moving into an SRE role who want a map of the territory, and managers who need a vocabulary for why the two teams keep overlapping. Experienced SREs will know the material; the Cisco and retail examples are the parts worth hearing.

## Related Conf42 talks

- Uma Mukkara's [Continuous Resilience with Chaos Engineering](https://www.conf42.com/Chaos_Engineering_2023_Uma_Mukkara_continuous_resilience) goes deeper on the chaos engineering slide.
- Indika Wimalasuriya's [Observability Maturity Model for AWS – From Reactive to Autonomous](https://www.conf42.com/Cloud_Native_2024_Indika_Wimalasuriya_observability_maturity_model) gives the same reactive-to-predictive journey a maturity scale.
- Gunnar Grosch's [Enhancing Hypothesis Development Through Resilience Modeling](https://www.conf42.com/Chaos_Engineering_2024_Gunnar_Grosch_hypothesis_development_resilience_modeling) turns resilience into testable hypotheses.

[Watch Nagarjuna Malladi's talk](https://www.conf42.com/DevOps_2025_Nagarjuna_Malladi_devops_resilience_engineering)

[Watch the talk on YouTube](https://youtu.be/HWMwXMdrs50).

## Watch the talk

[Shaping the Future of System Resilience: A DevOps Journey into Advanced Site Reliability Engineering](https://www.conf42.com/DevOps_2025_Nagarjuna_Malladi_devops_resilience_engineering) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
