# Workflow automation moves from hard-coded rules to models that adapt

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/workflow-automation-moves-from-rules-to-models

In short: Kowsick Venkatachalapathi of BNY at Conf42 Python 2025 on replacing script-driven workflows with ML, NLP and reinforcement learning, and how to roll it out.

Every time the standard operating procedure changes, somebody opens the code, edits the workflow stages, and ships a new release. At Conf42 Python 2025, [Kowsick Venkatachalapathi](https://www.conf42.com/Python_2025_Kowsick_Venkatachalapathi_workflow_automation_ml), Vice President of Software Development at BNY, argued that this cycle is the real cost of traditional automation, and that AI-driven workflows, where data rather than configuration decides the next step, are the way out.

It is a strategy talk, not an implementation session: no code, no Python, and a lot of headline percentages. Watch it for the framing and the rollout advice; look elsewhere for architecture.

## The problem with rule-based automation

Venkatachalapathi's description of traditional automation will be familiar to anyone who has maintained a BPM system. Workflows are written as rigid, script-driven processes in Java or .NET, with manual configuration, predefined stages and static rules that have little sense of context. When the business process changes, a developer has to rewrite the workflow and go through a full release, which is slow and expensive over the long run.

His alternative is a workflow whose stages are driven by data. In the BPMN and DMN world he works in, that means tasks and approvals generated from the data and the changing business process, with models that learn from history instead of a developer hand-editing branches.

## What the models are supposed to do

The talk lists where ML earns its keep, with numbers presented as industry figures rather than BNY results:

- **Fewer manual touches.** He claims AI-driven workflows can cut manual intervention by 50 percent and bring decision accuracy to 90 percent, by turning historical data into predictive models.
- **Finance.** Fraud detection models flagging fraudulent transactions with 95 percent accuracy.
- **Healthcare and manufacturing.** Predictive diagnostics spotting risks up to 18 months ahead, and predictive maintenance cutting unexpected equipment failures by up to 70 percent.
- **NLP.** Email that is parsed, prioritised and answered automatically, and chatbots that understand context and intent.

None of these is tied to a named system in the talk, so treat them as the upside case rather than a benchmark.

## Reinforcement learning for workflows that keep changing

The most technical idea is reinforcement learning. A reward-based agent learns from each interaction, refines its decisions and adapts to a changing environment. His example is supply chain management, where routing, inventory and logistics rules can be recalibrated as conditions shift, rather than re-coded.

He stacks the future of automation in four layers: robotics at the bottom for physical tasks, cloud computing for elastic infrastructure, IoT for real-time sensor data, and AI/ML at the top doing the learning and decision-making.

## Start with an audit, not a model

The rollout advice is the most reusable part. First, a process assessment to find the specific bottlenecks where ML would help. Second, data infrastructure, because models need clean, high-quality, diverse data before they are any use. Third, iterative implementation: targeted pilot projects with clear metrics, then progressive scaling. He closes on human and AI collaboration, with automation taking routine work so people spend more time on judgement and customers.

## Who should watch

Engineering managers and architects responsible for BPM or approval-heavy systems who need a framing for an ML roadmap. Engineers looking for code or model choices will want a more hands-on talk.

## Related Conf42 talks

- [Transforming Workflow Automation](https://www.conf42.com/Internet_of_Things_IoT_2024_Kowsick_Venkatachalapathi_ai_ml_workflow) by Kowsick Venkatachalapathi at Conf42 IoT 2024, an earlier version of this talk aimed at IoT.
- [Accelerating Operational Excellence: Integrating Automation, BPM, and SRE](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Mohit_Sachdeva_accelerating_operational_excellence) by Mohit Sachdeva at Conf42 SRE 2025.
- [Intelligent Kubernetes Workload Optimization with Deep Reinforcement Learning](https://www.conf42.com/Kube_Native_2025_Deepika_Annam_optimization_reinforcement_performance) by Deepika Annam of Nike at Conf42 Kube Native 2025, reinforcement learning applied to a concrete system.

[Watch Kowsick Venkatachalapathi's talk](https://www.conf42.com/Python_2025_Kowsick_Venkatachalapathi_workflow_automation_ml) or the [YouTube recording](https://youtu.be/ocTU94tvX7c).

## Watch the talk

[Transforming Workflow Automation: Leveraging AI and ML for Intelligent Decision-Making](https://www.conf42.com/Python_2025_Kowsick_Venkatachalapathi_workflow_automation_ml) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
