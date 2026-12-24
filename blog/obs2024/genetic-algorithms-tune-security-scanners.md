# Breeding better security scanners with genetic algorithms

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/obs2024/genetic-algorithms-tune-security-scanners

In short: Pratik Thantharate (Paycor) at Conf42 Observability 2024 on AI/ML for DevSecOps - evolved vulnerability detectors, LSTM monitoring and generated playbooks

Most security scanners are tuned by hand, one threshold at a time, until the false positives stop annoying people or the false negatives start. At Conf42 Observability 2024, Pratik Thantharate, Principal Software Engineer in Test at Paycor and a researcher in DevOps, ML and security, proposes letting evolution do the tuning: treat the scanner's parameters as genes, breed them against known vulnerable samples, and keep the fittest. He reports 30% fewer false positives and 25% better detection of novel vulnerabilities than the previous tooling.

The talk is a research overview of AI/ML across observability and DevSecOps, delivered fast and at a high level. The genetic algorithm section is the one with the most substance.

## Why traditional DevOps practices strain

Pratik's setup is familiar. DevOps broke down silos and sped up deployment, but environments now span microservices, serverless functions, containers and cloud services, and the logs, metrics and traces they emit arrive faster than people can read them. Rule-based anomaly detection struggles with that dynamism; ML models can learn what normal looks like across many metrics and flag multidimensional anomalies, such as an unusual pattern of API calls that might mean a breach rather than a simple CPU spike.

For root-cause analysis he points to causal inference and graph analysis, with an example worth keeping: a database slowdown traced back to a network misconfiguration three hops away.

## Can ML keep pace with continuous deployment?

"So in DevOps, speed cannot come at the cost of safety," Pratik said at Conf42 Observability 2024, and his answer is ML as a security multiplier. Threat detection models analyze network traffic, logs and user behavior to spot subtle, evolving attack patterns that signature-based tools miss. Vulnerability management becomes continuous scanning plus predictive analysis of which parts of an ever-changing attack surface are likeliest to be targeted, so defenses get prioritized. Threat modeling, traditionally a slow manual exercise, can be automated: map the architecture, find the data flows, flag the attack vectors and suggest mitigations.

## How do you evolve a vulnerability detector?

Genetic algorithms show up in two places in his work. First, generating test cases: variation produces unusual API call sequences and race conditions that a predefined suite wouldn't think of.

Second, and more interesting, tuning the detectors themselves. Each parameter, a pattern-matching rule or an anomaly threshold, is a gene. Candidate configurations run against a dataset of known vulnerable code; those that find real vulnerabilities while raising few false alarms count as fit. Selection, crossover and mutation run over thousands of generations. The result he reports is the 30% drop in false positives and 25% gain on novel vulnerabilities, which in practice means a security team that spends less time triaging noise. The talk doesn't detail the dataset or baseline, so read the numbers as his team's result rather than a general benchmark.

## What is an intelligent monitor?

Pratik describes a cognitive ops engine built on LSTM networks, which are good at sequences, trained on the stream of logs, metrics and traces from tools like New Relic and AppDynamics and on past incidents. When new telemetry arrives, the model reads it as a narrative rather than isolated data points. A generative model, GPT-3 in his description, then writes a playbook in plain language: for a looming database deadlock, something like a note that the pattern resembles a past incident, a suggestion to raise the connection limit and retry, and the exact command. Experience replay, borrowed from reinforcement learning, lets the engine revisit past incidents and learn which actions worked.

## What can go wrong?

He is clear about the risks. Models are only as good as their training data, and biased or incomplete datasets mean missed threats or false positives. Deep learning is opaque, which is a problem when the decision is security-critical, so interpretable techniques matter for trust. Analyzing user behavior raises privacy concerns, for which he suggests differential privacy, and autonomous decisions in a pipeline need governance. The people side matters too: DevOps engineers need ML basics, data scientists need to understand DevOps workflows, and security experts should steer the ethics.

## Who should watch

Security and platform engineers looking for ideas on where ML fits in a DevSecOps pipeline, especially the genetic tuning idea, which you could try on your own scanner rules. Expect concepts and results, not code.

## Related Conf42 talks

- Leonid Yankulin on [alerts you can act on](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix) at the same event.
- Chintan Udeshi on [real-time security at the edge](https://www.conf42.com/Observability_2025_Chintan_Udeshi_edge_realtime_security) at Conf42 Observability 2025.
- Indika Wimalasuriya on [observability antipatterns on AWS](https://www.conf42.com/Observability_2024_Indika_Wimalasuriya_ally_antipatterns_aws).

[Watch Pratik Thantharate's talk](https://www.conf42.com/Observability_2024_Pratik_Thantharate_secure_observable_devops)

[Watch the talk on YouTube](https://youtu.be/N85lZ5GwEDg).

## Watch the talk

[Forging a Secure and Observable DevOps Frontier with AI/ML](https://www.conf42.com/Observability_2024_Pratik_Thantharate_secure_observable_devops) at Conf42 Observability 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
