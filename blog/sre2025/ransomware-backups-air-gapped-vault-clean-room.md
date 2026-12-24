# Ransomware goes after your backups first, so lock and test them

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/ransomware-backups-air-gapped-vault-clean-room

In short: Trader Interactive's Srihari Pakalapati at Conf42 SRE 2025 on the 3-2-1-1-0 rule, logically air-gapped vaults and restoring into a clean room account.

If your recovery plan assumes the backups are fine, the attacker has already read it. At Conf42 Site Reliability Engineering 2025, Srihari Pakalapati, Principal Cloud and Security Architect at Trader Interactive, laid out a cloud backup architecture built for ransomware: immutable copies in a logically air-gapped vault in a separate account, keys the attacker can't touch, and restores into a fresh "clean room" account instead of the production account that just got owned.

It's a long, practical talk, and the reference architecture alone is worth the time.

## The attacker reads your backup plan too

Pakalapati opens with figures from the Sophos 2024 ransomware report: 59% of organisations surveyed were hit in the past year, and 94% of victims said the attackers targeted their backups. Encryption is the visible part; exfiltration usually comes first, so the attacker can threaten a leak as well as a lockout. He also notes that attackers can sit quietly in a network for two to three months before they start encrypting.

His list of response pitfalls is a good tabletop agenda on its own: no practised crisis communication plan, logging too thin to build a timeline, nobody knowing who can authorise a ransom payment (or whether paying a sanctioned group is even legal), wildly optimistic recovery estimates, and the worst one, discovering mid-incident that the backups are encrypted, incomplete or too old.

## Classify the data, then pick the RPO and RTO

Recovery planning starts with four questions: scope (how much data), RPO (how much you can afford to lose), RTO (how fast you must be back) and copies (how many you keep). You only answer them well after data classification, and he walks through a simple flow chart: if the business can't move forward without the data and it can't be recreated, it's truly critical.

He then maps tiers to targets: mission-critical systems such as payment processing under 10 minutes, business-critical ERP and customer-facing apps under an hour, operational tools under eight hours, administrative systems 24 to 48 hours. Each tier lands on a different point of the cost curve, from plain backup and restore through pilot light and warm standby up to active-active, where you pay for production twice.

## 3-2-1 grows two more digits

The traditional 3-2-1 rule becomes 3-2-1-1-0: three copies including production, two storage types, one copy offsite, one copy offline or immutable, and zero errors on restore verification. The fourth digit is the ransomware answer; the fifth is the one teams skip. He cites a Veeam survey finding that 40% of recovery attempts fail.

## The architecture: a bunker and a clean room

The reference design has three parts:

- **A local backup vault** in the production account for everyday operational restores, like rolling back a bad deployment.
- **A logically air-gapped vault** in a dedicated "data bunker" account, possibly in another region, with no network path from production. Backups are immutable and encrypted with service-provider-owned keys, so stealing customer key material doesn't help. In compliance mode the vault lock can't be lifted by anyone, root user included, once the cooling-off period ends.
- **A clean room account** for restores. Sharing works through AWS Resource Access Manager, so backups restore directly into another account without copying first.

He names AWS Backup and Google Cloud as offering logically air-gapped vaults, with Veeam among the third-party options. On top come MFA, least-privilege RBAC, geofencing on backup access, audit logs and anomaly detection on backup behaviour.

## A backup isn't a backup until you've restored it

The part most teams skip is automated restore testing: restore into a forensic account on a schedule, validate integrity and recovery metrics, scan the restored data for malware, alert on the result, then tear the resources down so the test doesn't quietly become a second bill. The talk ends on the human side: a cross-functional incident team, out-of-band communication channels in case your chat tool is the thing that got encrypted, step-by-step recovery playbooks, quarterly tabletops and at least an annual full recovery simulation.

## Who should watch

Cloud and platform engineers who own backups, security architects designing account structure, and SREs whose DR plan was written before ransomware gangs learned to delete snapshots. The examples are AWS-flavoured, but the account isolation pattern travels.

## Related Conf42 talks

- Kennedy Torkura on [defeating ransomware attacks with security chaos engineering](https://www.conf42.com/Chaos_Engineering_2022_Kennedy_Torkura_defeating_ransomware_attacks).
- Kyle Shelton on [disaster recovery preparedness using chaos engineering](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness).
- Lev Andelman on [the misadventures of disaster recovery in Kubernetes](https://www.conf42.com/Platform_Engineering_2024_Lev_Andelman_clusters_disaster_kubernetes).

[Watch Srihari Pakalapati's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srihari_Pakalapati_ransomware_readiness_backup)

[Watch the talk on YouTube](https://youtu.be/fVcUzO8ZPvk).

## Watch the talk

[Ransomware Readiness: Backup and Recovery in the Cloud](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Srihari_Pakalapati_ransomware_readiness_backup) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
