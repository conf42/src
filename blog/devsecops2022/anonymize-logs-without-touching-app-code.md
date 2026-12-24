# Anonymise your logs without asking developers for a release

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/anonymize-logs-without-touching-app-code

In short: Leonid Yankulin (Google) at Conf42 DevSecOps 2022 on moving log anonymisation out of app code into a DevOps-owned pipeline with Cloud DLP

If the fix for a social security number in your logs is a new application release, the fix is in the wrong place. At Conf42 DevSecOps 2022, Leonid Yankulin, Developer Relations Engineer at Google, compares three ways to anonymise PII, PHI and other sensitive data in logs, and argues for the one where the DevOps team owns it end to end and the application code doesn't change.

It's a compact architecture talk: one problem, three designs, and a Google Cloud reference implementation with the code on GitHub.

## Why are logs a compliance problem at all?

Logs usually show up in compliance programmes as evidence (audit trails, investigations), not as data that must itself comply with GDPR, HIPAA or PCI DSS. Yankulin splits the controls into preventive, detective and corrective, and splits the log lifecycle into access and ingestion. Access is the easy half: IAM, audit logs and storage controls work the same under most regulations. Ingestion is where it gets specific to industry and geography, because that is where you detect sensitive values and then either drop them or obfuscate them.

Obfuscation has a catch engineers will recognise. If an application (wrongly, as he admits many still do) uses a social security number as the user's identity, simply masking it breaks troubleshooting, because you can no longer follow one user's transactions. The masked value has to stay unique and stay the same for the same user.

The cost side, from his slides, cites a Coalfire report: for most organisations, growing compliance obligations now eat more than 40% of the security budget.

## Option one: let the developers do it

The engineering-first answer is to put detection and masking right where log lines are written. Yankulin lists what goes wrong. The R&D team owns a piece of specialised compliance logic it may not have the knowledge for. It runs inside the business process and eats its CPU. Any regulation change means a new application version even though nothing in the business changed. Different regions with different rules mean either messy configuration or several implementations. And it never sees the logs your load balancer and other infrastructure produce.

## Option two: a DLP service in the middle

Delegating to a data loss prevention service, commercial or in-house, moves the running and maintenance to DevOps, runs outside the application's resources and scales better across regions. It still leaves work for developers: the DLP needs structured logs with metadata about the source (which service, where, which environment), and the log shipping has to be redirected to it. And infrastructure logs are still not covered.

## Option three: push it into the cloud's log pipeline

His preferred design routes all log ingestion, application and infrastructure, through a proxy in front of the log backend and into DLP first. Managed platforms already add metadata and structure; elsewhere Fluentd or Fluent Bit can reformat stdout logs before forwarding. The pitch, as Yankulin said at Conf42 DevSecOps 2022: you can do it "in a scaled and flexible way without changing single line of code and keeping all the work within the DevOps team".

The Google Cloud reference architecture uses four managed services: Cloud Logging, whose log router replaces the hand-built proxy; Pub/Sub; Dataflow, the managed Apache Beam; and Cloud DLP for the detective and corrective controls. The streaming pipeline unpacks each Pub/Sub message, aggregates log entries into large batches, sends each batch to the DLP API, then writes the processed entries to a log storage bucket.

The batching is the practical detail worth stealing. Cloud APIs have quotas, and most providers charge per call, so sending many entries per request saves money each month and keeps up with log-heavy applications.

## Who should watch

Platform, SRE and DevOps engineers who have been handed a compliance requirement for logs, and anyone running in several regions with different rules. It's a design walkthrough with no live demo; the implementation is in the linked repo.

## Related Conf42 talks

- Arfan Sharif on [log management skills](https://www.conf42.com/DevSecOps_2022_Arfan_Sharif_log_eat_log_world_crucial_log_management_skills) at the same event.
- Phil Wilkins on [logs with Fluentd](https://www.conf42.com/Cloud_Native_2021_Phil_Wilkins_logs_fluentd) at Conf42 Cloud Native 2021.
- Sharath Chandra Adupa on [PII security in the cloud](https://www.conf42.com/Golang_2025_Sharath_Chandra_Adupa_security_pii_cloud) at Conf42 Golang 2025.

[Watch Leonid Yankulin's talk](https://www.conf42.com/DevSecOps_2022_Leonid_Yankulin_structured_logging_google_cloud)

[Watch the talk on YouTube](https://youtu.be/E4LlxRY9Vgg).

## Watch the talk

[Anonymize application logs in DevOps way](https://www.conf42.com/DevSecOps_2022_Leonid_Yankulin_structured_logging_google_cloud) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
