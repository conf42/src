# APIs that see the incident coming, and the rollout plan to get there

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/predictive-api-resilience-self-healing

In short: Vamsi Krishna Munnangi of Walmart at Conf42 Machine Learning 2025 on AI-driven API resilience, from intelligent optimization to self-healing.

An API that only reacts to failure has already failed somebody. At Conf42 Machine Learning 2025, Vamsi Krishna Munnangi, a senior software engineer in infrastructure engineering at Walmart, makes the case for moving API operations from reactive to predictive, with AI handling optimisation, threat detection and a growing share of incident resolution.

The talk is part vision, part playbook. The vision is a stack of impressive percentages; the playbook at the end is the part you can take to a planning meeting.

## Three pillars of a predictive API

Munnangi organises the idea into three pillars. Intelligent optimisation: algorithms that tune performance, balance traffic and allocate resources against real-time demand. Preemptive security: detecting threats before they escalate, using threat intelligence, behavioural analysis and context-aware authentication. And autonomous healing: systems that monitor continuously, predict failure points and apply corrective measures before users notice.

For the optimisation pillar he describes an API gateway scaling dynamically to 3,500 requests per second with a 67% throughput increase, deep-learning load balancing with 25% lower latency under heavy traffic, and reinforcement-learning-based caching that predicts frequently accessed content and cuts database load by 35%. The caching idea is the most transferable: if a model can guess what will be read next, your database doesn't have to answer the same question twice.

## Security at a million events a second

On the security side, Munnangi describes real-time analysis of a million security events per second, AI-powered contextual authentication that cuts unauthorised access attempts by up to 73%, and predictive threat detection that improves recognition speed by 58%. The framing is that traditional security waits for an attack to happen, while the predictive version looks for the early signal.

## Learn what normal looks like, then act early

The self-healing architecture starts with baseline models that analyse 50,000 events per second to learn normal system behaviour. From there, the early-warning layer flags problems 30 minutes before conventional tools, and recovery actions deploy in milliseconds. In his figures, automated resolution handles 70% of critical incidents and cuts mean time to resolution by 85%, with predictive models improving incident response by 12 to 15% a quarter as they learn from historical incidents.

Munnangi presents these as the gains from AI-driven API management in general rather than a single Walmart case study, so read them as targets, not a benchmark you'll hit on day one.

## Canary first, then everything

The roadmap is the strongest section, and it's pure SRE common sense applied to ML. Start with assessment: analyse your API infrastructure, find the resilience gaps and agree measurable objectives with stakeholders. Then a pilot on non-critical APIs only, deployed with canary techniques, to establish baselines and detection thresholds and check prediction accuracy against real incidents. Then gradual expansion across production, integrated with existing monitoring, with team training and a rollback plan ready. Finally, continuous optimisation with real operational data and measured ROI in downtime reduction.

His practical advice for getting started: assess your resilience maturity, identify the APIs that need the highest availability, begin with monitoring and analytics before adding prediction, and build a cross-functional team of API developers, ML specialists and site reliability engineers. Start small, scale fast.

## Who should watch

Platform and SRE teams responsible for API gateways who are being asked what AI can do for availability. The phased rollout is useful on its own; the numbers are best treated as motivation.

## Related Conf42 talks

- Nick Hodges on [self-healing systems](https://www.conf42.com/Chaos_Engineering_2022_Nick_Hodges_self_healing_systems).
- Roman Rastiehaiev's [comparison of open source API gateways](https://www.conf42.com/Cloud_Native_2025_Roman_Rastiehaiev_api_gateways_comparison).
- Birol Yildiz on [AIOps approaches to reduce alert noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise).

[Watch Vamsi Krishna Munnangi's talk](https://www.conf42.com/Machine_Learning_2025_Vamsi_Krishna_Munnangi_resilience_ecosystems_api)

[Watch the talk on YouTube](https://youtu.be/CtubB2KG5EQ).

## Watch the talk

[From Reactive to Predictive: AI-Driven API Resilience in Cloud Ecosystems](https://www.conf42.com/Machine_Learning_2025_Vamsi_Krishna_Munnangi_resilience_ecosystems_api) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
