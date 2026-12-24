# Open-source monitoring and logging on a startup budget

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/devops2025/open-source-monitoring-on-a-startup-budget

In short: Pradeep Gaddamidi at Conf42 DevOps 2025 on building logging and monitoring with Elasticsearch, Prometheus and Grafana when money is tight.

The free tier of Elasticsearch will not send your alerts to Slack. Pradeep Gaddamidi, a DevOps engineer at Evernote, found that out while building logging and monitoring for a budget-tight startup, and his Conf42 DevOps 2025 talk is a field report from that job: choosing open-source tools, sizing hardware, automating everything, picking the first SLIs, and handling incidents and workload when you are the whole team.

## Check every requirement before you choose free

His first lesson is to research before committing to open source and tick off every requirement your organisation actually has. The Slack alerting gap is his example. The workaround was a Python script that filtered alerts from the Kibana server log and posted them through a Slack webhook. It worked, but he calls it a backdoor, and the next missing feature might matter more.

Hardware is the second lever. Reading the Elasticsearch docs showed that not every node needs the same resources: master nodes are light and went on small VMs, while data nodes do the indexing and searching and got high-CPU machines. Paying for what each role needs is the cheapest optimisation there is.

## Automate even when it feels slower

For monitoring he used Grafana, Prometheus, Mimir and InfluxDB on a Kubernetes cluster, deployed with Helm charts. Infrastructure went through Terraform, and Ansible configured the Elasticsearch instances. Grafana dashboards live in Git and are deployed by CI/CD, so if someone breaks a dashboard he can recreate it by rerunning the pipeline. The payoff showed when logs grew: adding data nodes meant a few new entries in Terraform and a run, and the nodes were up within minutes. Click-ops is quicker on day one and slower forever after.

## Start with saturation

On SLIs his advice is to begin with basic alerts rather than fancy dashboards. Availability, latency, error rate, throughput and traffic all matter eventually, but for a startup he would watch saturation first: CPU load, memory, network bandwidth. Knowing how full the system is tells you whether it can handle the load before you tune anything else.

## Toil causes the incidents you inflict on yourself

He splits incidents into self-inflicted and natural. His self-inflicted one is honest: short on time, he never set up disk alerts on Elasticsearch and kept cleaning a full `/tmp` by hand, until the day it caused an incident. That is toil, and he suggests treating it as real work with its own tickets and team time. For the natural incidents, he wants proper root cause analysis and blameless postmortems, using the five whys. His chain goes from a failed disk to missing scaling to no time for the DevOps engineer, which lands on a planning problem, not a person.

## Say no, or say what is fragile

The last section is about workload. Commit only to what you can deliver. When he was given a week or two to build a complete logging and monitoring system, he built one with a single point of failure and told the team and management exactly that, so a failure would not be a surprise. Track work in tickets so it is visible, and document everything so you can hand over before a holiday.

## Who should watch

Solo DevOps and SRE engineers at small companies, and anyone asked to build observability with no budget. Teams on a paid observability platform can skip the tooling and still use the parts on toil and expectations.

## Related Conf42 talks

- [Logging in the Age of Cost-Cutting: Smart Strategies to Reduce Bills](https://www.conf42.com/Observability_2025_Venkata_Madhu_Prateek_Reddy_Kambala_logging_cost_cutting) by Venkata Madhu Prateek Reddy Kambala has more on keeping log costs down.
- [Reduce Toil by Improving Your Automation](https://www.conf42.com/DevOps_2024_Mandi_Walls_improve_automation_reduce_toil) by Mandi Walls covers the toil half of this story.
- [Exposing Log-Metrics To Prometheus With Best Practice](https://www.conf42.com/Site_Reliability_Engineering_2022_Samuel_Arogbonlo_logmetrics_prometheus) by Samuel Arogbonlo bridges logs and Prometheus.

[Watch Pradeep Gaddamidi's talk](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring)

[Watch the talk on YouTube](https://youtu.be/GzVN0bw95rQ).

## Watch the talk

[Mastering the Chaos: A DevOps Engineer's Journey to Cost-Effective Cloud Monitoring and Logging](https://www.conf42.com/DevOps_2025_Pradeep_Gaddamidi_cloud_cost_monitoring) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
