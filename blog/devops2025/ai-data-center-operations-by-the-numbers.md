# AI in the machine room, measured in failures, cooling and PUE

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/ai-data-center-operations-by-the-numbers

In short: Ashok Jonnalagadda of Hilmar Cheese Company at Conf42 DevOps 2025 reports what AI changed in data center maintenance, capacity, cooling and security.

Most AI-for-ops talks stop at dashboards. Ashok Jonnalagadda, Principal Infrastructure Engineer at Hilmar Cheese Company, went down to the physical layer at Conf42 DevOps 2025: fans, chillers, power and the servers they keep alive. His talk is a scorecard of what AI and ML changed in data center operations across four domains, with critical failures down 47% and resource utilisation up 31% as the headline results.

Be clear about the format before you press play. It is a short, results-first talk: slide after slide of outcomes, with little on the models, the data plumbing or the sensors behind them. Treat it as a target list for your own facility, not a build guide.

## Predictive maintenance is the anchor

The first domain is equipment failure. Through real-time monitoring and predictive analysis, Ashok reports a 47% reduction in critical failures, warnings arriving 72 hours ahead, and 96% prediction accuracy. Three days of notice is the interesting number here: that is enough time to order a part and schedule a window, which is the difference between maintenance and an incident.

## More workload on the same hardware

The second domain is resource optimisation. AI-driven placement lifted utilisation by 31%, which he says let the data center absorb 40% more workload with no extra hardware purchase. Load balancing work cut latency by 38%, to response times under 10 milliseconds.

## Cooling is where the money hides

Energy management gets its own section. Smart thermal management that tunes airflow in real time gave a 42% gain in cooling efficiency and 23% savings on cooling cost, with deep learning models reading environmental sensors across the floor. Ashok also reports power usage effectiveness below 1.25. Anyone who has paid a data center power bill knows why the cheese company cares about keeping things cool.

## Security and capacity planning

On security, the claims are a 98.5% threat detection accuracy, response time cut from five minutes to 45 seconds, and a false positive rate of 0.08% while watching more than a million security events a day.

Capacity planning is the one section with a method attached, in four steps: collect real-time server metrics, workload patterns and utilisation data across data centers; push more than 500 million data points through ML pipelines to find usage patterns and growth trends; produce 12-month capacity forecasts with neural networks and time-series analysis, at 96% accuracy; then act on them with automated scaling recommendations.

## The money and the hard parts

The financial summary: $2.4 million in annual savings from cooling, hardware and maintenance, a return on investment reached within the first 18 months, and $3.2 million in savings for large facilities above five megawatts. The abstract pitches the approach for anything from 1 MW to 50 MW.

Ashok names the integration challenges briefly: legacy systems, data quality across more than 50 enterprise databases that needed validation and standardisation, a skills gap, and the cultural shift from traditional to AI-driven operations. His roadmap points at edge AI processing, quantum-assisted optimisation, self-managing autonomous data centers and AI-driven sustainability.

## Who should watch

Infrastructure and facilities engineers building a business case for AI in their own machine room, who want a set of benchmark numbers to aim at. If you want the how (feature engineering for sensor data, model choice, rollout), you will need to follow up with Ashok directly; the talk does not go there.

## Related Conf42 talks

- [Vamsi Gadireddy on accelerating data center deployments](https://www.conf42.com/Kube_Native_2025_Vamsi_Gadireddy_datacenter_deployment_acceleration) at Conf42 Kube Native 2025.
- [Indika Wimalasuriya on AIOps for maintenance on AWS](https://www.conf42.com/Incident_Management_2024_Indika_Wimalasuriya_17_aiops_aws_maintenance).
- [Balakumaran Sugumar on anomaly detection from signals](https://www.conf42.com/Machine_Learning_2026_Balakumaran_Sugumar_anomaly_detection_signals).

[Watch Ashok Jonnalagadda's talk](https://www.conf42.com/DevOps_2025_Ashok_Jonnalagadda_ai_datacenter_operations)

[Watch the talk on YouTube](https://youtu.be/StzbPPXncAc).

## Watch the talk

[AI in the Machine Room: How Smart Algorithms Transformed Our Data Center Operations](https://www.conf42.com/DevOps_2025_Ashok_Jonnalagadda_ai_datacenter_operations) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
