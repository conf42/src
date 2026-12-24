# SRE 2.0 is GenAI use cases sorted by feasibility, pillar by pillar

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/genai-across-seven-sre-pillars

In short: Indika Wimalasuriya (Virtusa) at Conf42 SRE 2024 on SRE 2.0, a feasibility-versus-value map of GenAI use cases across seven SRE pillars

Indika Wimalasuriya, Associate Director and Senior Systems Engineering Manager at Virtusa, uses his Conf42 SRE 2024 talk to name a thing: SRE 2.0, site reliability engineering with generative AI built into every pillar. The useful part is not the label but the method. For each of seven SRE pillars he lists GenAI use cases, sorts them on a feasibility-versus-business-value grid, and walks one high-value case through its inputs, outputs and feedback loop.

Indika Wimalasuriya said at Conf42 SRE 2024: "I firmly believe SRE 2.0, which is adapting generative AI, will amplify your reliability."

## Why bother now?

He opens with the KPMG Generative AI Survey 2023: 77% of participants expect GenAI to have the largest impact on their business of all emerging technologies, 73% believe it will increase workforce productivity, 71% plan to ship their first GenAI solution within two years, and 64% expect a competitive advantage from it. IT, tech and operations came out as the function where respondents expected the most benefit, ahead of marketing, sales or R&D.

His second argument is about code. A survey he cites predicts that by 2026 half the code in our systems will come from generative models. If operations is a software problem, as SREs like to say, better-structured code means fewer things to page about, and SREs should use the same tools on their side of the fence.

## The complexity problem, briefly

Monoliths became microservices, monitoring became observability, on-prem became cloud, poly-cloud or hybrid. Each move added data sources, data volume and, in his words, an exponential rise in failure scenarios. That is the gap GenAI is supposed to fill.

## How do you make an LLM useful for operations?

Before the use cases he spends time on LLM risks (bias, misinformation, hallucinations, privacy, IP) and the three standard mitigations:

- **RAG with a knowledge base.** Load observability data, design documents, architecture diagrams, ITSM data and the CMDB into a vector database so the model answers from your estate, not its training set. His example: a remediation engine that already has hundreds of scripts your teams wrote should be in the context.
- **LLM agents.** He shows the AWS Bedrock pattern, where an agent breaks a task into steps and calls APIs at each one. If a remediation script needs the exact IP address of the target server, the agent fetches it from the CMDB instead of guessing.
- **Prompt engineering.** Clear objectives, relevant context, continuous evaluation, iterative refinement, plus the knobs: temperature, top-p, top-k, stop tokens, repetition and presence penalties.

## Seven pillars, one grid each

The core of the talk runs through observability; SLIs, SLOs and error budgets; system architecture and recovery objectives; release and incident engineering; automation; resilience engineering; and blameless postmortems. A few of the high-feasibility, high-value picks:

- **Observability:** generate anomaly detection models, predict bottlenecks and resource trends, and analyse logs to find root causes of performance issues.
- **SLOs:** recommend error budget allocations from business priorities and user expectations, and predict SLO violations before they happen. He admits picking the right SLO target is always a challenge; here the LLM proposes and stakeholders review.
- **Architecture and recovery:** predict the impact of failure scenarios on availability, estimate recovery times from incident history, and spot single points of failure in architecture diagrams.
- **Release and incident engineering:** generate runbooks, predict incident severity from incoming alerts, recommend real-time responses, write release notes.
- **Resilience engineering:** pick and run chaos experiments from identified risk factors.
- **Postmortems:** mine historical postmortems for recurring patterns. Teams write postmortems well; few ever compare fifty of them.

Every worked example has the same shape: inputs, LLM, output, then a human validation and feedback loop. That repetition is the real message.

## What should improve, and what can go wrong?

He measures success with the usual suspects: SLO alignment, change frequency, change failure rate, lead time, MTTD, MTTR and MTBF. He offers no figures of his own, so treat this as a framework, not a result.

The pitfalls list is short and correct: skipping validation, ignoring user feedback, ignoring ethics, and treating a model as a static solution. On ethics he passes on a meme: "don't ask a lady their age, gentlemen about the salary and LLM about their training data set."

## Who should watch

SRE managers building a GenAI roadmap who want a long list of candidate use cases with a prioritisation method attached. Engineers looking for an implementation or a benchmark should look elsewhere: there is no demo and no production data.

## Related Conf42 talks

- Indika Wimalasuriya on [AIOps for resilience on AWS](https://www.conf42.com/DevSecOps_2024_Indika_Wimalasuriya_aiops_resilience_aws) at Conf42 DevSecOps 2024.
- Asutosh Mourya on [integrating AI into SRE work](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Asutosh_Mourya_futureproofing_integrating_resilience), also at Conf42 SRE 2024.
- Michele Dodic and Anastasia Archangelskaya on [next-gen AIOps with eBPF and GenAI](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Michele_Dodic_Anastasia_Archangelskaya_journey_nextgen_aio), also at Conf42 SRE 2024.

[Watch Indika Wimalasuriya's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Indika_Wimalasuriya_amplifying_genai_reliability)

[Watch the talk on YouTube](https://youtu.be/PaA5I4lkvxo).

## Watch the talk

[SRE 2.0: Amplifying Reliability with GenAI](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Indika_Wimalasuriya_amplifying_genai_reliability) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
