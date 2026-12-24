# Block misconfigured cloud resources at the provider with native policy

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/sre2025/block-misconfigured-cloud-resources-at-the-provider

In short: Santosh Bompally of Humana demos Azure Policy and GCP org policies blocking bad deployments at Conf42 SRE 2025, as one pillar of cloud security posture.

Scanning Terraform in CI catches the misconfigurations that go through CI. Santosh Bompally's talk at Conf42 SRE 2025 is about the rest: the storage account someone clicks together in the portal at 5pm on a Friday. Bompally, Cloud Security Engineering Team Lead at Humana, shows how cloud-native policy engines (Azure Policy, GCP organization policies, AWS service control policies) deny bad resources at the provider, whatever path they arrived by, and where that fits in a full cloud security posture management setup.

## Four pillars, one gap

He structures CSPM as four layers:

1. **Infrastructure as code scanning**: policies in the pipeline and on pull requests, so misconfigurations are caught before merge. He covered this in an earlier session using an OPA agent to author IaC policies.
2. **Cloud-native validation**: provider-level policies that check every deployment, from IaC or the console. This is the focus of the talk.
3. **Runtime remediation**: event-driven functions that fix what slipped past the first two.
4. **Compliance reporting**: tying it all together so you can see the attack surface and prove compliance.

The argument for layer 2 is simple: shifting left is cheaper, but it only covers changes that go through your pipeline.

## The demo: TLS 1.0 gets through, then it does not

The Azure demo is worth watching because it shows the friction honestly. Bompally creates a storage account with minimum TLS 1.0 and networking open to all networks. Azure accepts it and only recommends TLS 1.2. He then assigns the built-in minimum TLS policy, first finds it is still in audit mode (it records one non-compliant resource but blocks nothing), switches the effect to deny, adds a custom message for developers, and tries again. This time validation fails until he picks TLS 1.2. Audit versus deny is the difference between a dashboard and a guardrail, and the demo makes that concrete.

He also shows compliance packs in Azure Policy: assign an initiative for a standard such as FedRAMP, ISO or NIST and every mapped policy applies at that scope.

On GCP, he opens organization policies under IAM, shows constraints such as public access prevention for storage, and demonstrates a custom machine type constraint: an oversized VM is rejected with a compliance violation, a default-sized one deploys. AWS gets a mention via service control policies.

## Remediation has a price tag

For runtime remediation, he asks a question teams often skip: what MTTR do you actually need for a misconfiguration, a day or ten minutes? Real-time event processing and auto-fix functions cost money, and the bill grows with event volume, so the target should be a deliberate trade between cost and risk. He adds anomaly detection and AI-driven insights for spotting permission creep in machine identities and for prioritising vulnerabilities by exposure.

## Exceptions need scopes and paperwork

The closing section is on exception management: when the business accepts a risk, make the exception temporary, risk-assessed, documented and approved, and watch for scope creep from one resource to several.

## Who should watch

Platform and security engineers running Azure or GCP who rely on pipeline scanning alone. The live demos make this more useful than a slide talk; you will see exact menus and the audit-versus-deny trap.

## Related Conf42 talks

- Vishnuvardhana Reddy Veeraballi on [cloud security posture management](https://www.conf42.com/Golang_2025_Vishnuvardhana_Reddy_Veeraballi_cloud_security_cspm) at Conf42 Golang 2025.
- Peter O'Neill on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent).
- Noaa Barki on [Open Policy Agent, Conftest and Gatekeeper for Kubernetes](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action).

[Watch Santosh Bompally's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Santosh_Bompally_comprehensive_approach_cloud)

[Watch the talk on YouTube](https://youtu.be/EjX9yS2sxgM).

## Watch the talk

[A Comprehensive Approach to Cloud Security Posture Management: Integrating Infrastructure as Code, AI-Driven Monitoring, and Reactive Security](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Santosh_Bompally_comprehensive_approach_cloud) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
