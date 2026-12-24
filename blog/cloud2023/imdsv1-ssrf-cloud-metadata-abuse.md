# An IP address, a port and IMDSv1 were all the attackers needed

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/imdsv1-ssrf-cloud-metadata-abuse

In short: Nader Zaveri and Brandan Schondorfer of Mandiant (Google Cloud) at Conf42 Cloud Native 2023 on how attackers chain SSRF with IMDSv1, and how to shut it

The attackers in this story never needed a username or a password. At Conf42 Cloud Native 2023, Nader Zaveri (Senior Manager, Incident Response & Remediation) and Brandan Schondorfer of Mandiant (Google Cloud) walk through a real intrusion where an SSRF bug plus the AWS instance metadata service in version 1 handed over EC2 role credentials, and the S3 data went out shortly after. The fix is a setting most environments still haven't flipped: require IMDSv2.

## What is the metadata service, and why is it a target?

Every cloud VM can ask a link-local address (169.254.169.254) about itself: IP, subnet, availability zone, and on AWS the temporary credentials of the instance role plus any user data script. AWS, Azure and GCP all have one. The address is not routable, so on its own it is harmless. Pair it with an application that can be tricked into making requests for you (server-side request forgery) and the outside world can read it.

Zaveri's point is that your vulnerability scanner stays quiet about it. He cites a Datadog study published just before the talk: 93% of EC2 instances across 600+ organisations still allowed IMDSv1, and 95% of those organisations had at least one such instance. Version 2 exists since November 2019, shipped after the Capital One breach used exactly this trick, but v1 stays enabled by default. "This is not a vulnerability. It is a misconfiguration," Nader Zaveri said at Conf42 Cloud Native 2023.

User data makes it worse. Startup scripts written in Bash or PowerShell routinely carry clear-text passwords, and anyone who can query the metadata service can read them.

## How did the attack actually go?

Schondorfer covers the forensics. A CVE in Adminer, the database management tool, disclosed in February 2021, allowed SSRF, and a proof of concept followed. Within about three months, a group Mandiant tracks as UNC2903 was spraying it across AWS address space; Mandiant's threat intel matched around 2,100 IP addresses scanning for the same thing. The attacker ran the PoC on an operational relay box, pointed the vulnerable Adminer login (with the driver set to Elasticsearch) at it, and the credentials came back on screen. From there it was the AWS CLI: list the buckets, copy the data. Reconnaissance to exfiltration took roughly three hours.

The demo reproduces this with IMDSv1 on, then repeats it with IMDSv2 required. The second run errors out: v2 needs a PUT to get a session token first, rejects requests carrying an X-Forwarded-For header, and the relay can't do either.

## Why is it so hard to investigate?

There is no HTTP log of who asked the metadata service for a token, and nothing you can turn on to get one. The team stitched the story together from three sources: web logs showing a 302 redirect and a 403 (which looked like failures and were the opposite), VPC flow logs showing the EC2 instance unexpectedly talking to the internet, and S3 object-level data events lining up with the copies. GuardDuty's InstanceCredentialExfiltration findings (inside and outside AWS) fired, but after the credentials were already taken. An alert, Zaveri notes, is not prevention.

Azure and GCP get partial credit: both require a metadata header and reject forwarded requests, though Zaveri points to research on abusing Azure managed identities and on adding SSH keys at GCP project level once you are on the box.

## What should you do on Monday?

The talk ends with a checklist:

- **Find it.** Security Hub, a CloudWatch metric for IMDSv1 use, an AWS Config rule, or open source tools such as Prowler, Metabadger and CloudMapper. `describe-instances` shows `HttpTokens: optional` for the exposed ones.
- **Remove or restrict it.** If nothing needs the metadata service, disable the endpoint. If something does, require tokens, limit the hop count to 1, and restrict access with iptables and IAM.
- **Keep it fixed.** Service control policies that refuse to launch instances without IMDSv2, the same guard in Terraform or CloudFormation, or IAM policies for single-account shops. Scan user data for secrets with Scout Suite.

There is also a side lesson on patching priority. Zaveri tells of a vulnerability disclosed on October 21, a PoC on the 27th, and a client breached on the 28th. "So it's only so much you can be ahead of these vulnerabilities," he said, which is why a published proof of concept should move a CVE to the top of the queue, and why the configuration fix matters more than any single patch.

## Who should watch

Anyone running EC2 who hasn't checked `HttpTokens` lately, and incident responders who want to know which AWS logs will and won't help them. It is a practical, front-line talk with two short demos, not a theory lecture.

## Related Conf42 talks

- Ashish Rajan on [running cloud security assessments](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021) at Conf42 Cloud Native 2021.
- Tanya Janca on [incident response for developers](https://www.conf42.com/Incident_Management_2023_Tanya_Janca_incident_response_developers) at Conf42 Incident Management 2023.
- Chris Webber on [achieving a higher level of cloud security](https://www.conf42.com/DevSecOps_2022_Chris_Webber_data_abyss_cloud_security) at Conf42 DevSecOps 2022.

[Watch Nader Zaveri and Brandan Schondorfer's talk](https://www.conf42.com/Cloud_Native_2023_Nader_Zaveri_Brandan_Schondorfer_cloud_metadata_abuse_threat_actors)

[Watch the talk on YouTube](https://youtu.be/1W7Ss9AaOn0).

## Watch the talk

[Old Services, New Tricks: Cloud Metadata Abuse by Threat Actors](https://www.conf42.com/Cloud_Native_2023_Nader_Zaveri_Brandan_Schondorfer_cloud_metadata_abuse_threat_actors) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
