# Read the replication SLA before the data centre catches fire

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/read-the-replication-sla-before-the-fire

In short: RADAR DevOps engineer Pradeep Gaddamidi at Conf42 SRE 2025 on real SRE incidents with GCS replication, certificate chains, missing logs and Terraform habits.

A dual-region bucket sounds like your data is in two places. Pradeep Gaddamidi, DevOps engineer at RADAR with a background in banking and financial services, learned at the worst possible moment that it isn't always, yet. At [Conf42 Site Reliability Engineering 2025](https://www.conf42.com/sre2025) he shared a set of real incidents and near misses, from a data centre fire to a missing intermediate certificate, each with the concrete fix he'd apply next time.

This is the good kind of war-story talk: specific, a little self-deprecating, and full of checklist items you can steal. His own summary of the job: "Deploying infrastructure is always a mix of planning and firefighting."

## The bucket that was dual-region, eventually

His team used Google Cloud Storage dual-region buckets and assumed replication between regions was instant. Then a data centre fire made objects in their bucket unavailable for up to two hours. Only afterwards did they find that default replication, as he describes it, guarantees 99.9% of newly written objects within one hour and 100% within 12 hours. Google's recommendation was turbo replication, which targets 100% replication to both regions within 15 minutes regardless of object size.

The lesson is boring and essential: before production, check that the product's terms actually meet your RPO and SLA needs, and read the conditions seriously. The feature they needed existed; nobody had turned it on.

## Certificates: the outage you can calendar

Public certificate validity dropped to one year, which means more renewals, and wildcard certificates reused across many places are hard to track. Gaddamidi's suggestions: Datadog synthetic monitoring to watch endpoints and expiry dates, or the Infinity plugin in Grafana to query endpoints for certificate information, plus documentation of where each certificate is installed.

His sharper story is a financial client's outage caused by a missing intermediate certificate. The server certificate is signed by an intermediate, which is signed by a trusted root, and if the chain is incomplete visitors get an error. The fix is a post-renewal habit: check the chain with SSL Labs, or run openssl against the endpoint with the showcerts option and confirm the verify return code is zero.

## Logs you can't reach are logs you don't have

An investigation into records missing from a database stalled because the database wasn't configured to emit useful logs, and the VMs that connected to it kept logs locally instead of forwarding them. The team had to hunt across machines. His rule: logging enabled and shipped to a central platform such as Datadog or Elasticsearch belongs on the pre-deployment checklist.

He's honest about his own miss. He set up an Elasticsearch logging system but, under time pressure, skipped the disk alert, and Elasticsearch stops ingesting when disk usage hits its watermark at 80%. The fix is to install monitoring and logging agents through configuration management like Ansible or Puppet as part of provisioning, so nobody has to remember.

## Terraform, and the free tier surprise

No Terraform incident here, but two habits. Prefer well-maintained public modules from the Terraform Registry over hand-written ones unless the use case is truly unique; he replaced many custom modules he'd written. And run plan and apply through CI/CD rather than from laptops, so teammates review changes before infrastructure appears, with a scanner checking the code for misconfigurations and exposed secrets.

The last stories are about scope creep in the SRE role: writing a Python cloud function to convert protobuf-formatted data into something Prometheus could ingest, and discovering that Slack alerting in their Elastic setup sat behind a paid tier, so they scripted their own. Hence his final rule: pilot tools in dev before production, so you learn the requirements before they become incidents.

## Who should watch

Early and mid-career SREs and DevOps engineers, and anyone writing a production-readiness checklist. Seasoned operators will recognise every story, which is exactly why the checklist items are worth copying.

## Related Conf42 talks

- [Lessons learned from writing thousands of lines of IaC](https://www.conf42.com/DevSecOps_2021_Eran_Bibi_Writing_Thousands_of_Lines_of_IaC), Eran Bibi (Firefly), Conf42 DevSecOps 2021
- [Preparing for disaster: going multi-region](https://www.conf42.com/Cloud_Native_2022_Ana_Van_Straaten_going_multi_region), Ana Van Straaten (Globant), Conf42 Cloud Native 2022
- [Mastering observability in distributed systems: tools, techniques and lessons learned](https://www.conf42.com/Observability_2025_Raghavender_Puchhakayala_tools_mastering_techniques), Raghavender Puchhakayala (JPMorgan Chase), Conf42 Observability 2025

[Watch Pradeep Gaddamidi's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pradeep_Gaddamidi_deployments_downtime_unexpected)

[Watch the talk on YouTube](https://youtu.be/VHlNNDyGC7k).

## Watch the talk

[Deployments, Downtime, and Unexpected Fires: An SRE Survival Story](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Pradeep_Gaddamidi_deployments_downtime_unexpected) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
