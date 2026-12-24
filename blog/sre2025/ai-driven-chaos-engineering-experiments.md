# Letting AI pick your chaos experiments

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/ai-driven-chaos-engineering-experiments

In short: Rahul Amte of Nivid Technologies at Conf42 SRE 2025 on adding ML to chaos engineering, from hypothesis generation to the tools that already support it.

Classic chaos engineering has a scaling problem: a human still has to decide what to break and then read the results. At Conf42 Site Reliability Engineering (SRE) 2025, Rahul Amte, Senior Cloud Engineer at Nivid Technologies, walked through how machine learning can take on both jobs, choosing experiments from observability data and analysing system behaviour as the experiment runs.

It's an introductory survey that starts from the basics, so it works well as a first talk on the topic for teams already doing some chaos work.

## The basics, briefly

Rahul recaps chaos engineering as controlled experiments that test whether a system holds up under turbulent conditions, a practice Netflix popularised with Chaos Monkey. The principles are the familiar list: define a steady-state hypothesis, introduce real-world disruptions, run in production, automate, and keep the blast radius small. The field has since grown from a single tool into an ecosystem including Gremlin, LitmusChaos and Chaos Toolkit, and it now plugs into CI/CD pipelines.

## Where the manual approach runs out

The limitation he names is human effort. Scenario selection is manual, analysis of results is barely automated, and that slows learning as systems grow. AI fits in at three points: generating dynamic test scenarios instead of a fixed library, predicting which components are likely to fail, and analysing behaviour in real time. The capabilities he lists are ML anomaly detection, failure forecasting, reinforcement learning for scenario planning, and NLP over past incident reports, which is a nicely underused data source.

## The workflow is a loop over your telemetry

His AI-assisted workflow runs from collecting observability data, to generating hypotheses, to designing experiments, injecting faults, and using real-time analytics for insight and remediation. The point he stresses is that the whole thing depends on the quality of your logging and monitoring data. He sketches a sample architecture on AWS that injects Chaos Monkey-style failures into EC2, with variants that take OpenTelemetry signals as input to anomaly detection models.

On tooling, his advice is to enhance rather than replace: Chaos Toolkit can use AI-based probes for validation, Gremlin can use ML insights to target attacks, and LitmusChaos supports AI-driven workflows.

## Keep a human in the loop

The challenges section is honest. AI adds complexity, models need tuning, data quality and governance become chaos engineering problems, and you have to decide how far to trust the model's choices. His best practices follow from that: start small in dev and sandbox environments, make the AI's decisions explainable, involve SRE, ML and DevOps teams together, and measure real impact with indicators such as availability and latency. He points to the awesome-chaos-engineering list on GitHub for tools, papers and community projects.

## Who should watch

Teams that run some chaos experiments and wonder what ML could add, and anyone who needs a broad map of the tools. Practitioners who want a detailed reinforcement learning setup or measured results won't find them here; the case studies are brief.

## Related Conf42 talks

- [Michele Dodic on chaos experiments under the lens of AIOps](https://www.conf42.com/Chaos_Engineering_2022_Michele_Dodic_chaos_experiments_under_the_lens_of_aiops).
- [Akram Riahi on chaos engineering alongside Litmus and Jenkins](https://www.conf42.com/Chaos_Engineering_2022_Akram_Riahi_chaos_engineering_alongside_litmus_and_jenkins), a hands-on pipeline example.
- [Gunnar Grosch on serverless chaos with AWS Fault Injection Simulator](https://www.conf42.com/Chaos_Engineering_2022_Gunnar_Grosch_serverless_aws_fault_injection_simulator).

[Watch Rahul Amte's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rahul_Amte_smarter_failure_testing)

[Watch the talk on YouTube](https://youtu.be/jqHLR-eLrkQ).

## Watch the talk

[AI and Chaos Engineering: Smarter Failure Testing for Resilient Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rahul_Amte_smarter_failure_testing) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
