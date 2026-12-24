# Rolling out HSM-backed encryption across 50 Oracle databases

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/hsm-encryption-for-50-oracle-databases

In short: Krishna Anumula of LTIMindtree at Conf42 Golang 2025 on HSM-backed Oracle TDE across 50 databases, with automated key rotation and minimal downtime.

Encrypting one Oracle database is a change ticket. Encrypting 50 of them, across versions from 11g to 19c, with four teams who each hold part of the keys, is a project. At Conf42 Golang 2025, Krishna Anumula, an Oracle database engineer at LTIMindtree with about 13 years in the field, walked through how his team put hardware security module (HSM) backed Transparent Data Encryption (TDE) on 50-plus databases for a client and automated the rollout down to near-zero downtime.

It is a practitioner's case study from the database side. There is no Go in it, and the value is in the sequence and the cross-team mechanics.

## Why the HSM, not just a wallet file

The databases held customer and personal data, including social security numbers, health insurance details and home addresses. The solution combined an HSM with AES-256 encryption and a key management infrastructure in which the master keys live in tamper-resistant hardware rather than on the database host. Krishna maps it to the regulations the client had to meet: GDPR, PCI DSS for cardholder data, HIPAA for health information and SOX for financial reporting controls.

Alongside encryption, the team masked credit card and personal data when cloning production into non-production, so developers testing on copies never see the real values.

## Patch first, then encrypt

The rollout ran in phases: preparation, configuration, encryption, validation and maintenance. Preparation meant patching every database and upgrading the older ones to 19c before HSM integration was possible. Configuration meant integrating the HSM with Oracle TDE through authenticated channels. Encryption covered tablespaces and sensitive columns. Third-party security experts then tested whether the data could be reached. Maintenance put key rotation on an automated schedule.

The first one or two databases were done by hand; everything after was scripted.

## The hard parts were not the crypto

Krishna's list of challenges is the most useful slide. Legacy versions needed upgrades and patches. Network setup between databases and the HSM required careful routing and certificate-based authentication. Encryption added I/O latency on busy transactional systems, which took buffer and tablespace tuning to fix. Master key backup, restore and disaster recovery needed meticulous planning, because a lost key means lost data.

## One script instead of four people on a call

The manual process needed the database engineer, the HSM team, the CyberArk team, the network team and security all present for hours. The team wrote Python and Bash automation that runs the steps and prompts each team only at its moment, for example to approve a password from their own machine. That turned a three-to-four-hour, all-hands session into one monitored execution.

Key management follows a clear lifecycle: generation in the HSM, distribution to Oracle wallets through automated channels, use by TDE, automated rotation and offline backups, with key copies kept physically in a vault room and refreshed every quarter.

## Results, as reported

Krishna reports that about 150 to 200 terabytes of data are now encrypted, audit time dropped by 30% thanks to centralised key management and cleaner audit trails, and the automation framework cut implementation time by 60%. He also reports query performance improving after the project, which he attributes largely to removing unused and unwanted connections during the work rather than to encryption itself.

## Who should watch

DBAs and security engineers facing a TDE or HSM rollout across a fleet of databases, and anyone coordinating several teams that each hold part of a secret. Next on his list is the newer Oracle release and quarterly rotation with zero downtime.

## Related Conf42 talks

- [Senthil Raja Chermapandian on patterns for encrypting data at rest](https://www.conf42.com/DevSecOps_2021_Senthil_Raja_Chermapandian_Encrypting_Data_Rest_cloudnative_apps) in cloud-native apps.
- [Trista Pan on dynamic data masking and encryption for MySQL and PostgreSQL](https://www.conf42.com/Quantum_Computing_2023_Trista_Pan_dynamic_data_masking_encryption_mysql_postgresql).
- [Victor Onyenagubom on data security and encryption in Kubernetes](https://www.conf42.com/Kube_Native_2024_Victor_Onyenagubom_data_security_encryption_kubernetes).

[Watch Krishna Anumula's talk](https://www.conf42.com/Golang_2025_Krishna_Anumula_encryption_data_security)

[Watch the talk on YouTube](https://youtu.be/Lae-19tGKfk).

## Watch the talk

[Enhancing Data Protection with HSM Encryption: A Case Study of Securing 50 Oracle Databases](https://www.conf42.com/Golang_2025_Krishna_Anumula_encryption_data_security) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
