# SRE for payment systems that must work on 2G and through blackouts

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/sre-payments-emerging-markets-offline

In short: Utham Kumar at Conf42 SRE 2025 on offline-first design, region-specific SLOs and phased SRE adoption for payment systems in emerging markets.

A 99.95% target means something different when the cell tower is on 2G and the power has been out since lunch. At Conf42 Site Reliability Engineering (SRE) 2025, Utham Kumar argued that SRE practices can carry payment systems in emerging markets, as long as you adapt them to local conditions instead of copying a datacentre playbook.

His setting is regions with thin banking infrastructure but wide mobile adoption, where digital payments are how underserved communities get financial services at all. The constraints are physical: power outages, slow and intermittent networks, and regulatory complexity that varies by country.

## Offline first, sync later

The architectural answer is a hybrid of cloud and edge. Process transactions locally, then synchronise once connectivity comes back. Utham presents this as what keeps transaction success rates at 97% or higher in difficult areas, and he links that number directly to trust: if a payment fails twice, the user goes back to cash. Edge computing, caching and robust synchronisation make up his second takeaway for tech leaders.

## Make SLOs fair to the conditions

The most transferable idea is context-adjusted SLIs and SLOs. A 99.95% success target might become 97% in rural zones where connectivity is outside the team's control. His reasoning is about people as much as numbers: targets that ignore reality demoralise teams, while regional targets keep them accountable for what they can influence. It's the error budget idea applied honestly to geography.

## The practices that moved the needle

He credits a set of standard SRE practices with cutting payment failures by more than 60%: distributed tracing across heterogeneous services, automated remediation so systems recover from regional failures without waiting for a human, and precise SLOs. Service mesh gets a mention for taking networking, security and observability out of application code, even alongside legacy systems; he reports faster incident resolution and fewer security incidents once policies were enforced uniformly.

His example is a rural healthcare payments platform on 2G with frequent power cuts, where an offline-first architecture and regional SLOs took transaction reliability from 78% to above 99%. The talk doesn't name the platform or the operator, so treat it as an illustration of the pattern.

## Roll it out in phases

The roadmap is deliberately incremental: start with baseline metrics and simple monitoring, then add distributed tracing and testing, and only then move to AI-driven predictive analytics. Machine learning shows up at that last stage, flagging unusual transaction patterns, routing data around poor networks and blocking suspicious activity in real time. Culture runs alongside: embed reliability champions in the development teams.

## Who should watch

Engineers building payments, mobile money or any transactional system for users with unreliable connectivity, and SRE leads wondering how to set SLOs for regions with very different realities. It's a short, high-level talk; the regional SLO argument is the part to take back to your team.

## Related Conf42 talks

- [Brian Loomis on building resilient cloud-native platforms for intermittent networks](https://www.conf42.com/Golang_2025_Brian_Loomis_cloud_platforms_resilience), the same constraint from the platform side.
- [Srinivas Reddy Mosali on scaling fintech infrastructure with zero downtime](https://www.conf42.com/Golang_2025_Srinivas_Reddy_Mosali_fintech_infrastructure_scaling).
- [Silpa Potluri on microservices architecture for IoT payment systems](https://www.conf42.com/Internet_of_Things_IoT_2025_Silpa_Potluri_payments_microservices_architecture).

[Watch Utham Kumar's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Utham_Kumar_scaling_financial_inclusion)

[Watch the talk on YouTube](https://youtu.be/H-MbxXhcQzg).

## Watch the talk

[Scaling Financial Inclusion: SRE Practices for High-Performance Payment Systems in Emerging Markets](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Utham_Kumar_scaling_financial_inclusion) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
