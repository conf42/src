# Encrypt and mask database columns in a proxy, not in a thousand services

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/shardingsphere-proxy-masking-encryption-no-code

In short: Trista Pan (SphereEx) at Conf42 Quantum Computing 2023 on column encryption and dynamic data masking for MySQL and PostgreSQL via ShardingSphere-Proxy

If you have a thousand microservices and a new rule that customer addresses must be encrypted at rest, you are not going to patch them one by one. Trista Pan, co-founder and CTO of SphereEx and a PMC member of Apache ShardingSphere, used her Conf42 Quantum Computing 2023 talk to show the alternative: put a SQL-aware proxy between the applications and MySQL or PostgreSQL, and let it encrypt, decrypt and mask specific columns with no application code changes.

It is a short, practical session, despite the event's name, and has nothing to do with qubits. The architecture comparison in the middle is the part worth keeping even if you never run ShardingSphere.

## Where in the data lifecycle does each control belong?

She starts from data lifecycle management: generate or collect, store and manage, share and use, then archive or destroy. Each phase gets its own controls. Collection needs trusted data sources. Storage and movement need encryption in transit (SSL/TLS, which most databases already support through configuration) and at rest. Sharing needs masking, because production data used for analytics, testing or training should not carry real SSNs into a test environment; masking scrambles the values while keeping their structure usable. And at the end, data you no longer need should expire or be archived, ideally automatically, with time-to-live settings on table rows. On algorithms she recommends the mature, popular ones such as AES over inventing your own.

## Application, proxy or database: where should encryption live?

Her comparison of the options is the most reusable part:

- **Application level.** Fine for a small case: developers call AES in the code. It does not scale across many services.
- **Proxy level.** A database proxy, firewall or gateway encrypts and masks on the way through. No application changes, and because a good proxy understands the query, policies can target individual columns.
- **Database level.** Depends entirely on what your database supports, and many encrypt or decrypt everything wholesale, which is inflexible.
- **File or disk level.** Even blunter: the disk has no idea which bytes are a user's private data, so it encrypts everything and you pay the performance cost on all of it.

She picks the proxy, for the two reasons above: zero code changes and partial, policy-driven encryption.

## How does ShardingSphere-Proxy do it?

Apache ShardingSphere is a top-level Apache project, a distributed SQL engine for sharding, scaling and encryption on top of existing databases, which she says has more than 1,500 contributors. It ships two clients: ShardingSphere-JDBC, a lightweight Java framework you pull in through Maven, and ShardingSphere-Proxy, which presents itself as a MySQL or PostgreSQL server. Applications connect to the proxy exactly as they would to the database; the proxy parses each statement, rewrites it, and handles sharding, read/write splitting, distributed transactions, encryption and masking. Helm charts and operators deploy it on Kubernetes in one step.

Rules are written in DistSQL, ShardingSphere's SQL dialect. Next to a normal `CREATE TABLE`, you create an encrypt rule naming the column and algorithm (AES in her example) and a mask rule for the column to mask.

## What does the demo show?

A `t_user` table with user id, name, telephone and address. Address gets an encrypt rule, telephone a mask rule. Insert rows through the proxy and query them back through the proxy: the address comes back as plain text, because the proxy fetched the ciphertext and decrypted it, while the telephone comes back partly masked. Query the database directly and the picture flips: the address column is ciphertext, and the telephone is stored in full, since masking is applied dynamically on read, not on write.

"Therefore for your application everything is transparent," Trista Pan said at Conf42 Quantum Computing 2023, while anyone who reaches the database itself, an attacker included, gets ciphertext. The steps (deploy the database, deploy the proxy, register the instance with DistSQL, create the table with both rules, insert, select) are in the deck so you can repeat it yourself.

## Who should watch

Platform and database engineers facing a compliance requirement across many services, and anyone weighing proxy-level encryption against application or disk encryption. If you need key management, rotation or performance numbers, the talk does not cover them; bring your own questions to the ShardingSphere docs.

## Related Conf42 talks

- Trista Pan on [a distributed, secure PostgreSQL ecosystem](https://www.conf42.com/Cloud_Native_2022_Trista_Pan_postgresql_distributed_secure_database_ecosystem) at Conf42 Cloud Native 2022.
- Siyuan Feng on [validating data masking in test data](https://www.conf42.com/DevSecOps_2026_Siyuan_Feng_datamasking_testdata_validation) at Conf42 DevSecOps 2026.
- Senthil Raja Chermapandian on [encrypting data at rest in cloud-native apps](https://www.conf42.com/DevSecOps_2021_Senthil_Raja_Chermapandian_Encrypting_Data_Rest_cloudnative_apps) at Conf42 DevSecOps 2021.

[Watch Trista Pan's talk](https://www.conf42.com/Quantum_Computing_2023_Trista_Pan_dynamic_data_masking_encryption_mysql_postgresql)

[Watch the talk on YouTube](https://youtu.be/s7tHhyxuXg4).

## Watch the talk

[Dynamic data masking & encryption for MySQL/PostgreSQL with no code changes](https://www.conf42.com/Quantum_Computing_2023_Trista_Pan_dynamic_data_masking_encryption_mysql_postgresql) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
