# A passed cloud audit means you convinced an auditor, not that you're secure

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/cloud2021/compliance-certificate-is-not-security

In short: Ashish Rajan (Cloud Security Podcast) at Conf42 Cloud Native 2021 on how real cloud security assessments differ from the docs, and why CSPM alone falls short

Every cloud provider publishes a Well-Architected framework, and almost nobody's account looks like one. At Conf42 Cloud Native 2021, [Ashish Rajan](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021), producer and host of the Cloud Security Podcast and a former cloud security consultant, told the practitioner's version of running cloud security assessments. His real title for the talk, he admits, would have been documentation versus reality.

The sharpest line comes at the end. Ashish Rajan said at Conf42 Cloud Native 2021: "a successful compliance certification doesn't really mean you're secure. It just does mean that you were able to convince an auditor that you are ticking all the boxes."

## What does the documentation assume?

The expected client, per the docs: one or two cloud providers, everything defined in CloudFormation or another code repository, cloud native services, several deploys a day, and nobody with SSH or RDP into production.

What he actually found as an auditor:

- **A single tenancy that hides hundreds of services.** A single network hosting many applications, a mix of containers, Kubernetes and VMs, monoliths carried over from a decade ago next to microservices.
- **A YAML file instead of access.** Teams deep into infrastructure as code who asked him to audit the template and gave him no access to the accounts.
- **Too much access.** A 25-person startup that handed him full admin out of trust. His advice: don't give admin access to an external auditor.
- **Account sprawl.** One business unit with 20+ accounts, because account separation was recommended and accounts are free.

The good counterexample: an enterprise with a central team that provisions every tenancy with security defaults, which gave him read-only access and asked him to bring his automation. He ran tools during the interviews and finished in about half the time.

So his first question in any engagement is which kind of migration this was, lift and shift or a real transformation, and how far along it is. And his warning about leaning only on the provider's own tooling: "don't just rely on cloud native and stop drinking the kool aid."

## Where does initial access come from?

He uses the MITRE ATT&CK cloud matrix but focuses on initial access, since everything else assumes it. The techniques collapse into three buckets: an exploited public-facing application (a bucket made public, a Kubernetes API open to the internet), stolen credentials (cloud IAM sharing the corporate password with no SSO or MFA, plus machine identities whose keys work while you sleep), and third parties, every CSPM, monitoring or other vendor you have handed a credential into your account.

## Point in time versus continuous

The argument he most wants to land is that you need both. Point-in-time assessments, by an auditor with a checklist or a practitioner with automation, produce an actionable backlog. Continuous tools, CSPM and CASB, give visibility against a standard such as CIS or NIST, but they are API-driven checklists without context. A public bucket that is meant to be public, or one covered by an account-level block, still shows up red. New services arrive in the tools later than in the console. The result is the wall of red that hides the real findings he would hand you on day one.

He points to Checkov from Bridgecrew and the infrastructure-as-code scanners as the next generation, catching problems at commit time. Open source tools come with the same lag on new services, so someone on the team has to keep them current. And hire an auditor who understands that cloud compute is ephemeral and IPs change under autoscaling.

## Who should watch

Anyone about to commission, run or survive a cloud audit, and CSPM owners staring at a dashboard full of alerts. It is opinionated and specific, from someone who has sat on both sides of the table.

## Related Conf42 talks

- Stuart Green on [why cloud threats depend on cloud maturity](https://www.conf42.com/Cloud_Native_2021_Stuart_Green_loud_thread_landscape_2021), at the same event.
- Vandana Verma on [secure architecture reviews in the cloud](https://www.conf42.com/Cloud_Native_2021_Vandana_Verma_secure_architecture), also at Conf42 Cloud Native 2021.
- Stephane Jourdan on [infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift) and what Terraform cannot see.

[Watch Ashish Rajan's talk](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021)

[Watch the talk on YouTube](https://youtu.be/LMa3gQR1jFU).

## Watch the talk

[Truth about running Cloud Security Assessments in 2021](https://www.conf42.com/Cloud_Native_2021_Ashish_Rajan_Cloud_Security_Assessments_in_2021) at Conf42 Cloud Native 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
