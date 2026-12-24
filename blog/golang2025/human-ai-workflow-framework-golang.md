# A Go framework for deciding what AI decides and humans keep

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/human-ai-workflow-framework-golang

In short: Rajarshi Tarafdar of JP Morgan Chase at Conf42 Golang 2025 on CWIF, a Go-based framework that splits decisions between AI and humans in automation-heavy industries.

Most automation projects argue about which model to use. At Conf42 Golang 2025, Rajarshi Tarafdar of JP Morgan Chase argued about something more useful: where the line between machine and human decisions sits. He presented the Collaborative Workflow Intelligence Framework (CWIF), which uses Go for the high-throughput data paths and draws explicit boundaries for what AI may decide alone and what a person must sign off.

It's a framework overview with case studies, not a code walkthrough, and the audio is rough in places. The structure is what's worth taking away.

## Four problems with modern automation

Rajarshi starts with the tensions any automation-heavy business knows: keeping human oversight where safety and standards require it, processing large data volumes in real time, integrating complex existing systems, and helping the workforce collaborate with AI rather than compete with it. CWIF is pitched as the bridge: a bidirectional flow where AI recommends, humans make the ethically sensitive or context-dependent calls, and feedback on outcomes keeps improving the models.

## Why Go carries the hot path

The Go case is familiar but well placed. Goroutines handle many concurrent data streams; static typing catches the class of runtime errors that, in a factory or a bank, cost revenue; and Go's readability helps engineers and data scientists work in the same codebase. In the architecture (data-collection microservices, an AI processing core, human interface components), Go powers the collection and transformation layers where concurrency demand is highest. He shows benchmarks comparing Go with the previous systems and with Python and Java implementations, reporting large speed-ups and lower memory use, without detailing the test setup.

## Three industries, one pattern

The case studies all follow the same shape, which is the point:

- **Manufacturing:** Go microservices collect and normalise data from mixed sensor networks; models predict maintenance needs; alerts go out; humans make the final call on complex maintenance and quality issues. He reports fewer production delays and less unplanned downtime.
- **Logistics:** AI plans routes and balances loads; human dispatchers review recommendations in unusual or critical situations. A regional logistics provider saw lower costs and better on-time delivery.
- **Financial services:** AI extracts data from loan applications, Go services run risk calculations with very low latency, and underwriters focus on the complex cases the system flags. A mid-size regional bank improved loan approval efficiency while keeping its risk profile.

He also reports higher worker engagement, which matches the framework's premise: people keep the judgement work.

## Roll it out in recommendation-only mode first

The implementation path is the most transferable part:

1. Map current processes and decision boundaries.
2. Run an advisory pilot where AI only recommends.
3. Move to supervised automation, increasing autonomy under oversight.
4. Keep optimising from performance data and feedback.

Go's modularity helps here, he notes, because clear service boundaries let you promote one decision type at a time. Change management and education run alongside, so workers understand how the system complements their role.

## Who should watch

Architects and engineering leads designing human-in-the-loop systems in manufacturing, logistics or finance, and anyone who needs a staged plan to take AI from advisory to autonomous. If you want Go internals, there's little here; if you need the decision-boundary vocabulary, it's a solid starting point.

## Related Conf42 talks

- [Rajarshi Tarafdar on human-AI symbiotic robotics in collaborative systems](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rajarshi_Tarafdar_human_ai_symbiotic), the same idea applied to robots.
- [Walter Demian Schroeder on going with workflows in Go](https://www.conf42.com/Golang_2022_Walter_Demian_Schroeder_workflows).
- [Avinash Sista on AI-driven motor health monitoring for industrial operations](https://www.conf42.com/DevOps_2026_Avinash_Sista_maintenance_industrial_ai), predictive maintenance in practice.

[Watch Rajarshi Tarafdar's talk](https://www.conf42.com/Golang_2025_Rajarshi_Tarafdar_ai_automation_workflows)

[Watch the talk on YouTube](https://youtu.be/--_J98nRWpo).

## Watch the talk

[Optimizing Collaborative Workflows with AI and Golang: A Scalable Framework for Automation-Heavy Industries](https://www.conf42.com/Golang_2025_Rajarshi_Tarafdar_ai_automation_workflows) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
