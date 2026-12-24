# Autonomous incident response has to earn its autonomy

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/autonomous-incident-response-earn-trust

In short: Smita Verma of Adobe at Conf42 SRE 2025 on rolling out AI incident response in phases, from observe-only to supervised actions to autonomy.

An AI that can roll back your production deploy at 3am had better be able to explain why. At Conf42 Site Reliability Engineering (SRE) 2025, Smita Verma of Adobe made the case for AI-powered autonomous incident response, and spent most of her time on the part vendors skip: how to roll it out so SREs actually trust it.

Her short version is in the closing line: "start small, start safely, but start now." The roadmap she gives for doing that is the reason to watch.

## Thousands of alerts a minute is a human-speed problem

The setup will be familiar. Microservices, containers and hybrid cloud add interdependencies, and alert volume can reach thousands per minute. One slow microservice ripples through its dependants, and finding the original fault by hand is, in her words, a needle in a haystack.

Autonomous systems answer that with pattern recognition across disparate data, contextual classification of what an anomaly means, and predefined playbooks executed at machine speed. The response actions she lists are concrete: isolate a compromised network segment, quarantine a suspicious container while redundant instances keep serving, redistribute compute during an incident, and roll back automatically when a deployment degrades performance.

## The 30-second timeline

The best slide is a timeline from a database case study. At T+0 an anomalous query pattern appears on the primary cluster. At T+1.5 seconds it is classified as likely resource exhaustion. At T+3 query throttling kicks in for non-critical services. At T+6 traffic moves to secondary replicas. At T+30 the SRE team gets an alert with the diagnostic data already attached.

Note the order. The humans are paged last, after the system has bought them time, and they arrive to a summary instead of a blank dashboard. That is the ergonomic win, regardless of what you think of the headline MTTR numbers.

A second case study covers a zero-day in a web framework, caught by behaviour anomalies rather than signatures, then contained and packaged into forensic data for the security team.

## Trust is a rollout plan

The section worth copying is the implementation path. Verma lays it out in five phases:

1. **Assessment.** Catalogue incident types and find high-volume, low-risk ones.
2. **Monitoring enhancement.** Improve telemetry, cut noise and tag data before automating anything.
3. **Passive learning.** Run the AI in observation-only mode. It predicts and recommends; humans compare its suggestions with what actually happened.
4. **Supervised automation.** The system acts, but only with human approval. Her analogy: supervised driving, with the SRE's hand still on the wheel.
5. **Full autonomy,** for well-understood incident types only, expanding as the system earns it.

Around that she adds guardrails: confidence scoring so an uncertain model escalates instead of guessing, read-only integrations at first, a tiered autonomy framework, full decision tracing (inputs, confidence, model used) and one-click override from the dashboard. Her first suggested use case is wonderfully unglamorous: automate the response to disk space alerts.

## Who should watch

SRE leads being pitched an AIOps product and wanting a sane adoption plan, and platform teams designing their own auto-remediation. The abstract's MTTR and false-positive figures come from enterprise deployments she does not name in detail, so the phased rollout is the takeaway, not the numbers.

## Related Conf42 talks

- [AI-Assisted Incident Response Using LLMs and MCP in Distributed Systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2026_Makarand_Gujarathi_assisted_incident_response) by Makarand Gujarathi shows the LLM-era version of the same idea.
- [AIOps: New Approaches to Reduce Alert Noise](https://www.conf42.com/DevSecOps_2024_Birol_Yildiz_aiops_alert_noise) by Birol Yildiz tackles the alert flood that comes first.
- [Pragmatic Incident Response: 5 lessons learned from failures](https://www.conf42.com/Site_Reliability_Engineering_2021_Robert_Ross_pragmatic_incident_response) by Robert Ross is the human-process baseline any automation should respect.

[Watch Smita Verma's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Smita_Verma_alerts_action_building)

[Watch the talk on YouTube](https://youtu.be/PFfch2EHEjc).

## Watch the talk

[From Alerts to Action: Building SRE-Focused AI-Powered Autonomous Incident Response Systems at Scale](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Smita_Verma_alerts_action_building) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
