# From scripts to self-managing clouds, and the data that has to be right

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/ai-cloud-automation-predictive-scaling

In short: Rahul Amte of Nivid Technologies at Conf42 Machine Learning 2025 on AI-powered cloud automation, from predictive scaling to automated remediation.

Rule-based automation does exactly what you told it, which is the problem once your cloud outgrows your rules. At Conf42 Machine Learning 2025, Rahul Amte, a cloud architect at Nivid Technologies working across AI infrastructure, DevOps and security, gives an introduction to AI-powered cloud automation: systems that learn from historical and real-time data to scale, optimise cost and fix incidents before a human gets paged.

It's a short overview talk, a good first stop for someone mapping where ML fits in cloud operations, rather than an implementation guide.

## Why rules run out

Amte's starting point is scale. Provisioning, scaling and monitoring are repetitive, and multi-cloud and hybrid strategies multiply the operational burden. Traditional automation follows fixed rules; AI-driven automation learns from data and adapts. In his list of core capabilities, AI detects anomalies such as traffic surges or failures, predicts future resource needs, optimises resource placement and triggers automated responses. Put together, that's his picture of a self-managing, self-healing environment.

## Three use cases worth stealing

Predictive scaling comes first. AI looks at historical usage to forecast demand and scales ahead of time; his example is an e-commerce flash sale over Thanksgiving or Christmas, where resources go up before the traffic arrives, keeping customers happy without paying for idle capacity the rest of the year.

Cost optimisation is second, and Amte makes a sharp point about it: most cost work today is reactive. Someone notices the bill, decides, then acts. AI can make it proactive by suggesting rightsizing, shutting down idle resources or moving to reserved instances, which matters after a decade of teams spinning up infrastructure left and right.

The third is incident management. AI can cut mean time to repair by detecting failures, correlating logs and metrics, and applying fixes or rerouting traffic, such as restarting a service or provisioning a new instance when a node fails. His framing is memorable: we already have monitoring as a service and alerting as a service, so why not remediation as a service?

## The tools already exist

Amte maps the providers' offerings: AWS DevOps Guru and CloudWatch anomaly detection, Azure Monitor and Advisor with AI built in, GCP AutoML and cloud operations tooling, plus third-party AIOps platforms such as Dynatrace and Splunk. None of this requires inventing a new platform; much of it is a matter of switching on and tuning what your provider ships.

## The catch is the data

The benefits he lists are the expected ones: higher uptime through proactive management, savings through smarter allocation, better security through anomaly detection, and DevOps teams spending time on improvements instead of firefighting. The challenges are more interesting. AI is only as good as its training data, and poor data quality leads to wrong decisions. Integration with legacy systems is hard. And blindly trusting automated decisions is risky, especially in regulated industries. That's the right caveat to end on: the automation that restarts your service at 3am needs to have learned from the right history.

## Who should watch

Engineers and managers new to AIOps who want a quick map of use cases and tools. If you already run predictive autoscaling and automated remediation, you can skip it.

## Related Conf42 talks

- Indika Wimalasuriya on [choosing an AIOps approach for predictive maintenance on AWS](https://www.conf42.com/Incident_Management_2024_Indika_Wimalasuriya_17_aiops_aws_maintenance).
- Manoj Kalakoti on [autonomous FinOps and cost governance at scale](https://www.conf42.com/Kube_Native_2025_Manoj_Kalakoti_finops_costgovernance_autonomous).
- Gandhi Mathi Nathan Kumar on [AI for incident management](https://www.conf42.com/Incident_Management_2025_Gandhi_Mathi_Nathan_Kumar_ai_automation_resilience).

[Watch Rahul Amte's talk](https://www.conf42.com/Machine_Learning_2025_Rahul_Amte_automation_operations_cloud)

[Watch the talk on YouTube](https://youtu.be/_pQGVsutvJ0).

## Watch the talk

[AI-Powered Cloud Automation – How AI and ML are transforming cloud operations and resource management](https://www.conf42.com/Machine_Learning_2025_Rahul_Amte_automation_operations_cloud) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
