# An Azure landing zone is the foundation you pour before workloads

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/cloud2025/azure-landing-zone-foundations

In short: Srinivasarao Thumala of Microsoft at Conf42 Cloud Native 2025 explains Azure landing zones, management groups and the accelerator for greenfield and brownfield.

Nobody builds a stadium and then wonders about the foundations, yet plenty of cloud estates start with one subscription and a credit card. Srinivasarao Thumala, Senior Customer Engineer at Microsoft, gave a clear introduction to Azure landing zones at Conf42 Cloud Native 2025: the reference structure of management groups, subscriptions and policies that makes an Azure estate governable before the first big migration lands.

This is a Microsoft engineer explaining Microsoft's own guidance, and it is an intro. If you have never drawn a management group hierarchy, it is a good 20 minutes.

## Where the landing zone sits in the journey

Srinivasarao places it in the Microsoft Cloud Adoption Framework, which runs through define strategy, plan, ready, adopt, govern, manage and secure. The landing zone belongs to the ready phase: after you know why you are moving and what depends on what, and before tools such as Azure Migrate, Azure Site Recovery and Database Migration Service start moving workloads.

He is frank about why customers struggle. Teams used to traditional IT lose concepts in translation to the cloud model, their operating models do not fit cloud delivery, and they want control and a compliant platform they can trust.

## One subscription is a trap

A recurring customer conversation, he says, is single versus multiple subscriptions. Subscriptions have limits for some resource types (virtual networks are his example), so a growing estate eventually needs more of them. Management groups sit above subscriptions and let you apply access, policy and compliance to many at once, segmented by environment (prod, pre-prod, dev, QA) instead of subscription by subscription. RBAC gets easier for the same reason.

## The reference shape

The conceptual architecture starts at the tenant and identity, then a root management group with platform, landing zone and sandbox groups beneath it. Platform splits into three subscriptions:

- **Identity**: for example Active Directory servers.
- **Management**: Log Analytics, Azure Policy and related tooling.
- **Connectivity**: VPN, ExpressRoute and the hub of the network.

Application teams then deploy into their own landing zones under the landing zone group. Srinivasarao stresses that not everyone needs the full design. A small organisation might keep identity, management and networking in one platform subscription with a couple of landing zones; a large one might have hundreds of subscriptions.

## Start, align or enhance

Organisations arrive at different stages. Greenfield ones, with nothing in production on Azure yet, can use the Azure landing zone accelerator: a portal-based deployment of the full conceptual architecture, or the same thing via ARM templates, Bicep or Terraform, optionally with a partner's automation. Brownfield ones, for instance an estate designed for ten applications that now needs to host a hundred, align with the reference by adding policies, building the management group hierarchy, tightening RBAC, improving the network and centralising security, which can mean moving resources between subscriptions. Mature estates enhance: turn business risks into policies, monitor violations, remediate.

## Who should watch

Engineers and architects starting an Azure estate or inheriting a messy one, and platform teams who need a shared vocabulary with their Microsoft account team. Seasoned Azure platform engineers will know it already.

## Related Conf42 talks

- [Atif Siddiqui on enterprise flight off an Azure landing zone](https://www.conf42.com/Cloud_Native_2024_Atif_Siddiqui_enterprise_flight_azure) is what comes after the foundation.
- [Carlos Solis Salazar on management and security with Azure Arc](https://www.conf42.com/DevSecOps_2024_Carlos_Solis_Salazar_azure_management_security) extends governance to servers outside Azure.
- [Aleksandra Drobnjak on real-world Azure attacks](https://www.conf42.com/Cloud_Native_2026_Aleksandra_Drobnjak_security_zerotrust_encryption) shows what weak foundations invite.

[Watch Srinivasarao's talk](https://www.conf42.com/Cloud_Native_2025_Srinivasarao_Thumala_azure_cloud_transformation)

[Watch the talk on YouTube](https://youtu.be/5y5xystzKuI).

## Watch the talk

[Azure Landing Zone: Accelerating Your Cloud Transformation](https://www.conf42.com/Cloud_Native_2025_Srinivasarao_Thumala_azure_cloud_transformation) at Conf42 Cloud Native 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
