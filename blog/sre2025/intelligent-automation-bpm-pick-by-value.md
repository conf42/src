# Automate the processes worth automating, not the easy ones

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/intelligent-automation-bpm-pick-by-value

In short: Mohit Sachdeva at Conf42 SRE 2025 on pairing intelligent automation with BPM, picking processes by business value, and why governance decides scale.

The automation programmes that pay back are the ones that choose processes by business value, not by how easy they are to script. At Conf42 Site Reliability Engineering (SRE) 2025, Mohit Sachdeva of Guru Gobind Singh Indraprastha University, New Delhi, gave an overview of intelligent automation (IA) combined with business process management (BPM): why the pairing works, which tools lead, and the governance and change management that separate a scaled programme from a pile of pilots.

This is a business-level talk. It sits closer to the operations and enterprise architecture end of the conference than to SLOs and pagers, which is useful context if you are the engineer being asked to support the automation platform.

## The numbers behind the hype

Mohit opens with Deloitte research: 73% of organisations are already on an intelligent automation journey, 58% are using AI to scale automation platforms, average return on investment arrives in about 11 months, and 93% report outcomes that meet or exceed expectations. Whatever your view of survey data, that is a lot of companies already running bots against their business processes.

The benefits he attributes to combining IA with BPM fall into three areas. Process efficiency: cycle times cut by up to 90% and roughly 30% of employee time freed from repetitive tasks. Data utilisation: real-time analytics and faster retrieval, with business process integration keeping data consistent across previously siloed applications. Customer experience: satisfaction up 20 to 30% and service 40 to 60% faster.

## Machines take the grunt work, humans keep the steering wheel

The core argument is that IA is not about replacing people. Machine learning lets a BPM system monitor, analyse and adjust processes on the fly without manual intervention, while humans stay in the loop for strategic oversight. Natural language processing and conversational AI handle more of the customer journey, reading context and emotional signals to personalise support. Mohit's phrase for the combination of adaptive automation and human judgment is that it makes the pairing "very deadly", which is the most enthusiastic thing anyone has said about BPM in a while.

## Pick the tool for the process

He surveys the main platforms: UiPath for end-to-end automation with process mining, Automation Anywhere as a cloud-native platform built to scale, Pega Systems for orchestration and case management, and Kofax for document-heavy processes with RPA and advanced OCR. His advice is the right one: tool choice depends on your business needs and strategy, not on the vendor slide.

Process selection follows the same logic. His pyramid puts business value at the top, with finance, HR and tax departments as typical starting points, and recommends a formal selection framework so automation stays aligned with strategic goals.

## Governance and change management decide whether it scales

The section most engineers will nod along to is governance. Mohit says 69% of high-performing organisations run an automation centre of excellence, and success comes from balancing central standards with local execution and clear roles across business and technical teams. That is how a programme gets past its first pilots.

Change management is called foundational: involve teams early, be transparent about how roles will change, and invest in reskilling. He notes that leading companies redesign workflows so people and machines work together rather than in isolation. On architecture, he wants a modular stack with enterprise-wide standards and continuous refinement, citing 47% of successful organisations using process mining for continuous improvement.

The future he sketches is hyperautomation: AI, RPA, BPM and analytics integrated, process intelligence to find high-value targets, and self-healing, adaptive workflows. For an SRE audience, self-healing workflows are the familiar idea wearing a business suit.

## Who should watch

Engineering and operations leaders evaluating an automation programme, platform teams asked to support RPA and BPM tooling, and anyone who needs a vocabulary for talking to the business side. If you want implementation detail or SRE practice, this talk stays at the strategy level.

## Related Conf42 talks

- [Reduce Toil by Improving Your Automation](https://www.conf42.com/DevOps_2024_Mandi_Walls_improve_automation_reduce_toil) by Mandi Walls brings the same question down to the operations team.
- [RPA-Driven Automation in Salesforce Ecosystems](https://www.conf42.com/Platform_Engineering_2025_Uday_Bheemarpu_salesforce_rpa_ecosystems) by Uday Bheemarpu shows RPA bridging legacy and modern systems.
- [SAP Production Planning with Hyperautomation](https://www.conf42.com/DevSecOps_2024_Karthiksai_Chenna_hyperautomation_sap_operations) by Karthiksai Chenna is a concrete hyperautomation case.

[Watch Mohit Sachdeva's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mohit_Sachdeva_accelerating_operational_excellence)

[Watch the talk on YouTube](https://youtu.be/CaX7XlddV1I).

## Watch the talk

[Accelerating Operational Excellence: Integrating Automation, BPM, and SRE for Digital Enterprise](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mohit_Sachdeva_accelerating_operational_excellence) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
