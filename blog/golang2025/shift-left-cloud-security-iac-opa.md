# Catch cloud misconfigurations in the pipeline with IaC scans and OPA

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/shift-left-cloud-security-iac-opa

In short: Santosh Bompally of Humana at Conf42 Golang 2025 on shift-left cloud security with IaC scanning in OPA and KICS, native policies and auto-remediation.

A storage account with public network access and HTTPS-only turned off should never reach the cloud, and with a policy check in CI it doesn't. At Conf42 Golang 2025, Santosh Bompally, Cloud Security Engineering Team Lead at Humana, laid out a layered approach to cloud security posture management (CSPM) and demoed the first layer live: Terraform and Bicep templates with deliberate misconfigurations failing a pipeline scan built on Open Policy Agent rules.

He opens with a disclaimer worth repeating: the material is his own research, not his employer's. The talk is about cloud security practice; Go is the community it was presented to, not the subject.

## Misconfiguration is the customer's side of the bargain

Santosh grounds the talk in the shared responsibility model. Providers secure their part; customers own IAM, encryption and service configuration. He cites the Cloud Security Alliance and Gartner on misconfiguration being the main cause of cloud incidents and largely the customer's fault, and points at the growing size of compliance fines, such as GDPR rules about where certain data may live. With tens or hundreds of services each having settings that change with every release, configuration complexity is the attack surface.

## Four pillars, each catching what the last missed

His model has four layers:

- **IaC scanning** before deployment, with policies wired into the version control system so every merge request is checked.
- **Cloud-native policies** (Azure Policy, GCP organisation policies, AWS organisation policies) for deployments that skip IaC, such as console clicks or a vendor provisioning into your tenant.
- **Runtime remediation** driven by events: a resource change triggers an Azure Function, Lambda or Cloud Function that fixes the drift, followed by a verification step.
- **Compliance monitoring and reporting** that maps posture to standards, prioritises risk and increasingly uses AI for anomaly detection and behavioural analysis.

## The demo: a pipeline that refuses bad templates

The demo app, Insights AI, has Terraform modules and an equivalent Bicep version. The storage module allows public network access, disables HTTPS-only traffic and opens blob access to the world, the kind of settings behind real breaches where exposed keys met open endpoints. The CI stage pulls the Checkmarx KICS image, runs a scan with both built-in and custom policies, prints the results and fails the build.

The custom policies are the interesting bit. For each rule there are positive and negative sample templates showing the misconfigured and expected shape, and the query itself is written in Rego. It checks the storage account attributes and reports which specific resource fails, which matters when a module deploys dozens of them. Developers see exactly what to fix before anything reaches the cloud.

## Why shift left pays for both sides

His argument for doing this in CI is about people as much as risk. Developers get feedback while they can still fix the code themselves, and security teams learn about problems before runtime. The alternative, security forcefully changing resources at runtime, causes drift and sometimes breaks applications.

## Exceptions need a process too

The closing section is mature advice. Pick tools that cover every cloud you actually run, not just the big three. Define which benchmarks are non-negotiable and which can take exceptions. Every exception, whether a missing capability or an accepted risk, needs documented approval from the business, the application owner and security, and must be applied consistently across IaC, proactive, reactive and monitoring layers. He promised a part two on cloud-native controls.

## Who should watch

Platform and security engineers setting up policy-as-code for Terraform or Bicep, and teams whose cloud findings keep getting fixed by hand after deploy. The demo is short but complete enough to copy the pattern.

## Related Conf42 talks

- [Ara Pulido on policy-as-code for Kubernetes with OPA and Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper).
- [Joshua Arvin Lat on IaC security best practices and strategies](https://www.conf42.com/DevSecOps_2023_Joshua_Arvin_Lat_iac_security_best_practices).
- [Stephane Jourdan on infrastructure drift](https://www.conf42.com/Cloud_Native_2021_Stephane_Jourdan_infrastructure_drift), the problem runtime remediation cleans up.

[Watch Santosh Bompally's talk](https://www.conf42.com/Golang_2025_Santosh_Bompally_security_iac_threat)

[Watch the talk on YouTube](https://youtu.be/zMkj97tq2Hk).

## Watch the talk

[Enhancing Cloud Security with IaC and AI-Driven Threat Detection: A Golang Perspective](https://www.conf42.com/Golang_2025_Santosh_Bompally_security_iac_threat) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
