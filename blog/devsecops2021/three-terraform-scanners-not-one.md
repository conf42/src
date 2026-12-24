# Your Terraform pipeline needs three scanners, not one

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/three-terraform-scanners-not-one

In short: Pawel Piwosz (EPAM Systems) at Conf42 DevSecOps 2021 on running Checkov, TFSec and Terrascan side by side, because each catches different misconfigurations

No single free Terraform scanner is enough. At Conf42 DevSecOps 2021, Pawel Piwosz, Lead Systems Engineer at EPAM Systems, ran Checkov, TFSec and Terrascan against the same deliberately broken templates, got three different answers, and concluded that you need all three in the pipeline before you can be roughly 90% sure your infrastructure code is clean.

His working definition of the tool sets the tone. "Infrastructure as code is a fast, dynamic, programmable way to deploy hidden misconfigurations everywhere," Pawel Piwosz said at Conf42 DevSecOps 2021.

## How bad is the misconfiguration problem?

He opens with numbers, mostly from 2020 reports. The IBM and Ponemon Institute study puts the average breach at 280 days from start to containment, 207 of them spent just finding it, and attributes 19% of breaches to cloud misconfiguration. Imperva's 2019 leak of API keys and TLS certificates came from a network misconfiguration, a hardcoded API key and unencrypted records, and took ten months to spot. Capital One, the same year, exposed more than 100 million records through IAM policy mistakes and unencrypted storage.

A Sonatype survey of 300 professionals adds the day-to-day picture: 36% had suffered a serious breach from cloud misconfiguration, and almost half of the teams saw more than 50 misconfigurations a day. Only 33% check templates manually before deployment; 27% check after. And 4% reported spending more than 500 hours a week on infrastructure-as-code security, which he translates as twelve people doing nothing else.

IAM and security groups top the list of offenders. The security group failure mode will be familiar to anyone who has ever needed to test something quickly and did not know their own IP address.

## Why does dev count as production?

His rule is to control everything before it deploys, and to treat the first environment in the chain with production-level suspicion. He asks whether you would open an account at a bank whose dev and QA environments had just been exposed.

"If we deploy templates, it is already too late," Pawel Piwosz said at Conf42 DevSecOps 2021.

That means shift left for infrastructure too: static analysis in CI/CD, pipelines that break on findings, and policy engines such as Open Policy Agent for enforcement across environments.

## What does each scanner actually find?

The demo uses the Accurics test templates, which are written to be problematic, and runs each tool with defaults only. He says the beauty lies in simplicity, so no tuning.

- **Checkov** (Bridgecrew, Python): 44 checks passed, 58 failed, each with the resource, file, line and a fix guide. It also flags things like a missing security group description, which he points out is not really a security issue, so skipping checks matters.
- **TFSec** (Aqua, Go): ten critical findings plus high, medium and low, fewer than Checkov but not a worse tool. It is happiest with Terraform installed.
- **Terrascan** (Accurics, now Tenable): 38 policies violated, 20 high, 13 medium and 5 low. The slowest of the three, but it can run as a standing API server the pipeline calls.

Then all three go into an AWS CodePipeline built with CloudFormation, running in parallel after the source step. All three emit JUnit reports and all three can fail the pipeline. On a different repository the reports showed Checkov at 20 failed and 84 passed, Terrascan at 14 failed and 16 passed, and TFSec at 11 failed with no pass count, which he dislikes because it makes trend metrics harder.

The live demo also fought back: a Vagrant box refused to cooperate, and the fallback EC2 instance went up with a wide-open security group, which he flagged on camera as exactly what not to do.

## Scanners do not see drift

Drift, the undocumented manual change nobody can explain, is the harder half. Someone always holds elevated privileges, and detection tools miss things; even CloudFormation's own drift detection catches a lot but not everything. He points to driftctl and to paid offerings from Bridgecrew and Accurics for continuous monitoring, and argues for everything as code: policy, security, drift detection and remediation.

His closing line is the one to tape to the monitor: "please do not pretend that you have security."

## Who should watch

Teams that already ship Terraform through CI and want a quick comparison of the free scanners, with real output. It is an intro-level demo, not a tuning guide.

## Related Conf42 talks

- Peter O'Neill on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent) at Conf42 SRE 2022.
- Stephane Jourdan on [infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift) at Conf42 Cloud Native 2021.
- Joshua Arvin Lat on [IaC security best practices](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices) at Conf42 DevSecOps 2023.

[Watch Pawel Piwosz's talk](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates)

[Watch the talk on YouTube](https://youtu.be/W8abhX_9AmE).

## Watch the talk

[Security testing for Terraform templates](https://www.conf42.com/DevSecOps_2021_Pawel_Piwosz_security_testing_terraform_templates) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
