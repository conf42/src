# Scan the RDS snapshot, not the database, to find what will leak

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/imperva-snapshot-cloud-database-posture

In short: Mor Manor (Imperva) at Conf42 Cloud Native 2022 on scanning RDS snapshots in an isolated VPC to tie misconfigurations to the sensitive data at risk

Most cloud security reviews check the walls and forget to check what's inside. At Conf42 Cloud Native 2022, Mor Manor, Head of Innovation & Operations at Imperva, showed Imperva Snapshot, a tool that restores a copy of an AWS RDS or Aurora snapshot into a throwaway VPC, scans it, and tells you which misconfigured databases hold the data you'd least like to read about in the news. The takeaway: a misconfiguration only tells you half the risk. You also need to know what sits behind it.

It's a product talk, and he says so. The parts worth your time are the scanning design and the findings from real users.

## Why look at the data, not just the config?

He opens with two numbers: over 31 billion records compromised in 2020, most of them in cloud breaches, and Gartner's prediction that through 2025, 99% of cloud breaches would trace back to customer mistakes. Then two stories. A marketing firm leaked over 340 million personal records in June 2019 from a database that was simply publicly accessible. A financial firm exposed 7 million usernames and passwords in July 2020 through an unencrypted database and a public S3 bucket.

His point is that neither team lacked a firewall. They lacked visibility. So the tool reports on three things side by side: misconfigurations and bad practices, known vulnerabilities (CVEs, patch state), and the data itself, meaning classification, PII and PCI counts, and compliance level.

## How do you scan a database without its password?

This is the clever bit, and the part Imperva filed a patent for. The tool never asks for database credentials. It takes an existing snapshot, restores it into an isolated VPC, and resets the master password on the restored copy. Production is never touched.

The whole flow runs from public CloudFormation templates. A root template collects parameters, a setup template checks the prerequisites (the database is RDS or Aurora, a snapshot exists, a VPC is available, everything sits in one region), and an installer template creates three Lambdas:

- **Sandbox**: builds the networking, restores the snapshot into the isolated VPC, and deletes every resource it created at the end.
- **Scanner**: resets the master password on the restored copy, then runs the assessment and data classification queries.
- **Reporter**: collects the results and emails a PDF.

The isolation is strict: new security groups and route tables, no internet gateway, and IAM roles scoped only to the resources created for the scan. It also doesn't need admin permissions to run.

## What did the scans actually find?

The three anonymised examples rhyme, which is the point. A marketing organisation had excessive permissions, an unencrypted database, a publicly available snapshot and over 200 known vulnerabilities, sitting on over 1.2 million email addresses, over 500,000 personal identifiers and over 100,000 phone numbers. Mor Manor said at Conf42 Cloud Native 2022, "the database itself is not even encrypted. Easy win for the bad guys."

A financial firm had the same pattern plus disabled notifications for security group changes, with 500 passwords, 100 credit cards and almost 2,000 mobile numbers found. A cloud services company had close to 100 known vulnerabilities and 20,000 email addresses. Lining up posture against content is what lets you decide which database to fix first.

## The three settings to check today

His closing advice needs no tool at all. Watch for excessive permissions. Don't leave snapshots public: if you share one between environments, "make sure that if you make a snapshot publicly available for a certain amount of time, change it into a private mode right away." Encrypt the database and its snapshots. And turn on notifications for security group changes on your databases.

A public snapshot is the database backup equivalent of leaving the house key under the doormat, and then posting a photo of the doormat.

## Who should watch

AWS operators and security engineers who run RDS fleets, and anyone who has ever made a snapshot public for a quick test. The abstract also promises a research piece on a vendor misconfiguration and the disclosure process; the recording sticks to the tool and the user findings. It's AWS-only (RDS and Aurora).

## Related Conf42 talks

- Josh Stella on [cloud control plane compromise attacks](https://www.conf42.com/Cloud_Native_2022_Josh_Stella_cloud_control_plane_compromise_attacks), at the same event.
- Aviram Shmueli on [five open source security tools](https://www.conf42.com/Cloud_Native_2022_Aviram_Shmueli_5_open_source_security_tools).
- Prashanth Reddy Kora on [data security in the cloud](https://www.conf42.com/DevSecOps_2024_Prashanth_Reddy_Kora_data_security_cloud) at Conf42 DevSecOps 2024.

[Watch Mor Manor's talk](https://www.conf42.com/Cloud_Native_2022_Mor_Manor_inside_cloud_databases_data_security_posture)

[Watch the talk on YouTube](https://youtu.be/iYO_a-wLv44).

## Watch the talk

[Inside your cloud databases – the truth about your data security posture](https://www.conf42.com/Cloud_Native_2022_Mor_Manor_inside_cloud_databases_data_security_posture) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
