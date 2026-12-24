# Every Kafka topic needs an owner and a second pair of eyes

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/kafka-topics-need-owners-klaw

In short: Muralidhar Basani (Aiven) at Conf42 DevSecOps 2023 on governing thousands of Kafka topics, ACLs and schemas with self-service approvals in Klaw

Creating one Kafka topic, granting producer and consumer access and promoting it to a higher environment can take at least ten emails and two to three hours of command execution, not counting the time waiting for humans to reply. Muralidhar Basani, Staff Software Engineer at Aiven, opened his Conf42 DevSecOps 2023 talk with that and then showed the fix: Klaw, an open source toolkit that puts every topic, ACL, schema and connector behind a request, an approval and a named owning team.

Honest scope: Klaw is an Aiven open source project, Apache-licensed, and the talk is built around five demos of it. The governance problems he describes apply whatever tool you use.

## Why does Kafka get messy?

Kafka is easy to adopt for its scalability, retention and reliability, and the trouble only shows once the project grows. Large companies end up with hundreds or thousands of topics, and the questions pile up. Who is allowed to produce or consume on this topic? Who owns it, its connector, its schema? How do you promote tested configs from lower to higher environments? Is access control really enforced? How do you back up the configuration for disaster recovery?

When the answers live in email threads and spreadsheets, nobody knows who ran which command, and manual releases cause outages. Schemas are the sharpest example. Basani points out that many Kafka consumer clients run into deserialisation issues when a new schema version is released on a topic, unless the right compatibility is set.

His analogy is a library: a pile of books where you can't find anything, against shelves that are categorised and track who has rented which book, and for how long.

## Why weren't existing tools enough?

He credits CMAK (Kafka Manager from Yahoo) for its friendly UI, Julie GitOps for keeping metadata in Git with CI/CD, and Provectus's UI for Apache Kafka for observability and troubleshooting. The gap: a user can still create a topic or ACL directly on the cluster without approval, and nothing records ownership, so there is nobody to contact when something breaks.

## Governance, self-service, security, automation

Klaw is built on four principles:

- **Governance**: roles, ownership, audit, naming conventions, and Klaw as the single source of truth. It detects manual changes on the cluster, notifies admins and can sync them.
- **Self-service**: teams create, promote, edit and claim topics, request producer and consumer access, schemas and connectors, without waiting on an infrastructure team.
- **Security**: Kerberos and SSL to the clusters, login through Active Directory or SSO, and ACL details (IP addresses, principals) masked for teams that don't own the topic.
- **Automation**: provisioning, promotion across environments, metadata sync and notifications on every request.

Under the hood are two Spring applications and a React UI. Ownership metadata and configs live in a metastore (H2 by default, MySQL or another RDBMS for production), and it connects to any number of Kafka clusters.

## The four-eyes principle, demoed five times

Every change follows the same pattern: one user requests, another approves, only then does Klaw apply it to the cluster. The demos run it with two users, William and Jennifer: creating a topic, a consumer ACL on a topic owned by another team (the owning team decides), a schema request, and promoting a topic from dev to test.

Do you really need two people for this? Basani's answer is yes: topics and ACLs are infrastructure, and infrastructure as code gets peer-reviewed. Is ownership mandatory? Also yes. "Basically this ownership gives responsibility to them," Muralidhar Basani said at Conf42 DevSecOps 2023.

## Disaster recovery is a sync away

The last demo is the most practical. A superadmin with sync permission pulls topic configuration from a cluster into Klaw; in the demo, 162 topics show as out of sync and get assigned to a team in one bulk action. It syncs in both directions, so after an outage Klaw can reinstate topics and ACLs on a new cluster. It syncs configuration only, never the messages on the topics.

## Who should watch?

Platform teams running shared Kafka clusters for many product teams, and anyone whose topic requests currently arrive as emails or Jira tickets. Schema registry support covers Aiven's Karapace and Confluent Schema Registry.

## Related Conf42 talks

- Natan Silnitsky on [migrating to multi-cluster managed Kafka with zero downtime](https://www.conf42.com/Cloud_Native_2022_Natan_Silnitsky_migrating_multi_cluster_managed_kafka_0_downtime) at Conf42 Cloud Native 2022.
- Dewan Ahmed on [who manages the credentials for your data infrastructure](https://www.conf42.com/DevSecOps_2022_Dewan_Ahmed_managing_credential_managed_database) at Conf42 DevSecOps 2022.
- Alex Olivier on [decoupled authorization](https://www.conf42.com/DevSecOps_2023_Alex_Olivier_modernizing_auth_decoupled_abac), also at Conf42 DevSecOps 2023.

[Watch Muralidhar Basani's talk](https://www.conf42.com/DevSecOps_2023_Muralidhar_Basani_simplifying_kafka_governance)

[Watch the talk on YouTube](https://youtu.be/x9lX7rJ6yN4).

## Watch the talk

[Simplifying Kafka Governance for Developers](https://www.conf42.com/DevSecOps_2023_Muralidhar_Basani_simplifying_kafka_governance) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
