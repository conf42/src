# The case for running mission-critical SAP on Microsoft Azure

Conf42 Blog, 2026-12-05. https://www.conf42.com/blog/chaos2025/sap-workloads-on-microsoft-azure

In short: Lurduma Reddy Thirumala Reddy of Intone Networks at Conf42 Chaos Engineering 2025 on HANA M-series VMs, Entra ID SSO, Power Platform and TCO for SAP on Azure.

If your company's general ledger runs on SAP, moving it to the cloud is less a migration than a heart transplant. At Conf42 Chaos Engineering 2025, Lurduma Reddy Thirumala Reddy, a senior SAP consultant at Intone Networks and an SAP Basis and HANA administrator with more than 17 years of experience, made the business case for running mission-critical SAP workloads on Microsoft Azure.

Set expectations accordingly: this is an overview of Azure's SAP offering and the benefits Microsoft and its customers report, not an engineering walkthrough of a specific migration. It's useful as a map of which Azure pieces matter for SAP and why.

## What runs where

The talk sorts SAP workloads into three groups. SAP HANA runs on Azure's M-series VMs, built for memory-intensive databases. SAP NetWeaver applications (ERP, SCM, CRM and the rest of the Business Suite) run on certified infrastructure. S/4HANA is positioned as the future-proof target with real-time analytics and automation, with a reduced total cost of ownership on Azure.

The availability story leans on redundant data centres, availability zones, automated failover and disaster recovery. One practical point that gets less airtime than it deserves: elastic scaling earns its keep during month-end and year-end close, when SAP suddenly wants far more CPU and memory than the other 28 days.

## The integrations are the real draw

For a team already on Microsoft, the strongest argument is the neighbourhood. Thirumala Reddy highlights three integrations:

- **Microsoft Entra ID** for single sign-on across the SAP estate and centralised identity governance.
- **Power Platform** for dashboards, workflow automation and mobile apps on top of SAP data without heavy coding.
- **Azure Integration Services**, with pre-built connectors to more than 1,000 enterprise applications for real-time data sync.

He also covers the compliance portfolio (more than 90 standards, including GDPR, HIPAA and SOC 2 Type 2), encryption and threat monitoring through Azure's security tooling, and the 25-plus-year partnership between Microsoft and SAP behind the certified reference architectures.

## The numbers, and how to read them

The talk is generous with figures: up to 60 percent lower infrastructure cost through pay-as-you-go, 30 to 40 percent savings on licensing with Azure Hybrid Benefit, about 30 percent lower operating expense through automation, an average 45 percent reduction in TCO, deployments 40 percent faster with pre-configured templates, 75 percent better system performance, and full ROI within 18 months. These are presented as typical customer outcomes rather than measurements from one project, so treat them as targets to test in your own business case.

His closing advice is the part to keep: start from a cloud roadmap tied to business outcomes and your existing SAP investments, then build a migration plan with milestones, risk mitigation, testing protocols and business-continuity measures for the cutover.

## Who should watch

SAP Basis teams, enterprise architects and IT leaders drafting the case for moving SAP to Azure, who want a list of the services and arguments in one place. Engineers looking for migration tooling detail will want a more hands-on session.

## Related Conf42 talks

- [Azure Landing Zone: Accelerating Your Cloud Transformation](https://www.conf42.com/Cloud_Native_2025_Srinivasarao_Thumala_azure_cloud_transformation) by Srinivasarao Thumala at Conf42 Cloud Native 2025.
- [AI-Driven Master Data Governance for Agile Incident Management in SAP](https://www.conf42.com/Incident_Management_2025_Gobinath_Kasimayan_sap_governance_agility) by Gobinath Kasimayan at Conf42 Incident Management 2025.
- [Chaos engineering at Microsoft with Azure Chaos Studio](https://www.conf42.com/Chaos_Engineering_2022_John_EngelKemnetz_azure_chaos_studio) by John EngelKemnetz at Conf42 Chaos Engineering 2022.

[Watch Lurduma Reddy Thirumala Reddy's talk](https://www.conf42.com/Chaos_Engineering_2025_Lurduma_Reddy_Thirumala_Reddy_operations_workloads_scalability)

[Watch the talk on YouTube](https://youtu.be/BdgYKCJg2gQ).

## Watch the talk

[Transforming Enterprise Operations: Optimizing Mission-Critical SAP Workloads on Microsoft Azure for Scalability and Efficiency](https://www.conf42.com/Chaos_Engineering_2025_Lurduma_Reddy_Thirumala_Reddy_operations_workloads_scalability) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
