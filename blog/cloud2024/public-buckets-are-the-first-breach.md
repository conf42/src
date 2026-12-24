# Cloud security starts with what you made public by accident

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/cloud2024/public-buckets-are-the-first-breach

In short: Sena Yakut (Lyrebird Studio) at Conf42 Cloud Native 2024 on cloud security basics, from no public resources to alerts with a plan

Most cloud breaches don't need a zero-day. They need a bucket somebody made public in 2019 and a CloudTrail nobody switched on. At Conf42 Cloud Native 2024, Sena Yakut, Senior Cloud Security Engineer at Lyrebird Studio and an AWS Security Hero, walks through a short, opinionated to-do list for keeping attackers out of an AWS or Azure estate, and the first item is the boring one that matters most: stop exposing things you don't have to.

It is a practitioner's checklist rather than a tour of one service, and it is honest about that. If you run cloud accounts and nobody has ever owned security for them, this is a good half hour.

## Why is cloud security such a mess?

Sena lists six sources of pain: too many providers, product requirements that change faster than threat models, a shared responsibility model that companies don't fully read, a sprawl of resources (used and unused), a matching sprawl of attack surfaces (endpoints, networks, databases, AI and IoT services), and tools that get bought, installed and forgotten.

Her one-line summary of the threat: "So we love the cloud, so attackers do." The numbers she brings come from the Orca Security 2024 State of Cloud Security Report: 91% of organisations have at least one vulnerability older than ten years, and 46% have one more than 20 years old. Containers, storage buckets and virtual machines are the asset types malware hits most, which is also a fair description of what most of us run.

## Public by default is the expensive default

The top recommendation is blunt: do not use public resources unless you really, really need them. A static website with public photos in S3 is fine. A bucket an attacker can write to, or wipe, is not. Neither is a publicly reachable database, a container registry that leaks credentials, or an exposed Amazon SageMaker notebook someone else gets to run models in on your bill.

She also flags the denial of wallet amplification attack: large files sitting publicly in S3 that someone downloads on repeat until your invoice becomes the outage.

## Know what you have, then read the manual

The second item is inventory: which resources, where, why, with which vulnerabilities, misconfigurations (unused access keys, public buckets, CloudTrail not enabled) and endpoints (load balancers, Lambda functions, API Gateway). Cloud security posture management tooling and CIS benchmark scores are, in her words on the slides, not enough but a good start.

Then the item developers love least: read the documentation. Her argument is practical. Many security features are only off because nobody knew they existed, and reading the docs cuts dependence on outside help.

## An alert without a plan is just noise

Sena calls alerting the most important thing in the cloud: anomalies, threats against resources, and configuration changes, like an attacker quietly creating a new IAM user for themselves. But getting alerts is half of it. Each one, false positives included, needs analysing, and the team needs a plan for what happens next. Monitoring rounds it out, with a useful side effect: the same visibility catches cost anomalies.

Encryption gets the best line of the talk. Sena Yakut said at Conf42 Cloud Native 2024: "We need to dance like no one is watching. Encrypt like everyone is." In transit and at rest, current TLS versions, and keeping up as old protocols get retired.

## The human items are the hard ones

The last three are about people. Be open to change: she quotes what she calls "the most dangerous phrase in English languages. We always done it this way." Don't isolate teams, because developers, architects and security engineers each see different parts of the risk, and siloed teams end up analysing the same vulnerability twice. And think "what if": what if these credentials leak, what does the attacker do next, and what do we do after that.

## Who should watch

Developers and DevOps engineers who have inherited cloud accounts and need a priority order, and small teams without a dedicated security function. Seasoned cloud security engineers will recognise every item; it may still be useful as a talk to send to the rest of the org.

## Related Conf42 talks

- Ashish Rajan on [cloud security assessments](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021) at Conf42 Cloud Native 2021.
- Mor Manor on [data security posture inside cloud databases](https://www.conf42.com/Cloud_Native_2022_Mor_Manor_inside_cloud_databases_data_security_posture).
- Vishnuvardhana Reddy Veeraballi on [CSPM](https://www.conf42.com/Golang_2025_Vishnuvardhana_Reddy_Veeraballi_cloud_security_cspm) at Conf42 Golang 2025.

[Watch Sena Yakut's talk](https://www.conf42.com/Cloud_Native_2024_Sena_Yakut_securing_sky_cloud)

[Watch the talk on YouTube](https://youtu.be/sIvMnQeDxAs).

## Watch the talk

[Securing the Sky: Strategies for Protecting Against Cloud Hacking](https://www.conf42.com/Cloud_Native_2024_Sena_Yakut_securing_sky_cloud) at Conf42 Cloud Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
