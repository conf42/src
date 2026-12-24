# SecretOps, or how to stop asking Steve for the .env file

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/secretops-five-layers-past-the-env-file

In short: Nic Manoogian (Doppler) at Conf42 DevSecOps 2024 on SecretOps, a five-layer framework for storing, governing, syncing, rotating and auditing secrets

Code has Git, compute has Kubernetes and Terraform, and secrets usually have a password manager and a person called Steve. At Conf42 DevSecOps 2024, Nic Manoogian, Head of Engineering at Doppler, proposes SecretOps: a layered framework for automating the secrets lifecycle, from a single source of truth up to rotation that no human ever sees. His test for where you stand: can you rotate a key today without fearing an outage?

Nic is upfront that he demos Doppler throughout, and equally clear that he's selling the framework, not the product. The layers apply to whatever store you run.

## Where are the secrets, and who has Steve's file?

The talk is built around a story from his first job. He cloned a Python app, ran it, hit a missing Google Maps API key, and was sent to Steve for the `.env` file, which arrived over chat. Which values were Steve's own? Where would a new SendGrid key go, and how would it reach staging and production?

That's the **storage** layer. Storage isn't just keeping secrets safe, it's centralising them so everyone knows where to find them and where to put new ones. The enemy is sprawl: the monolith's secrets in AWS Secrets Manager, CI's in GitHub Actions, overlap between them, and soon nobody can say what a rotation would break. In the demo, adding a key to dev immediately flags it as missing in staging and production, before the code that needs it ships.

## Who gets access, and how do changes reach prod?

**Governance** covers access rules, onboarding and offboarding: a new developer shouldn't need to find Steve, and a departing one should lose access at once. At Doppler, no developer has access to secrets in any production environment. Nic adds that not every org works that way and that the policy has downsides; the point is that your tooling should enforce whatever policy you pick.

He also wants secrets tracked like Git: an audit log with before-and-after diffs and a one-click rollback when someone typos the database password. He calls this table stakes. For production changes without production access, he shows change requests: a developer proposes values for dev, staging and production, sees the diffs for environments they can read but not for production, and approvers sign off per environment before anyone applies it. File-a-ticket-with-ops, made self-service.

## Getting secrets to where they run

**Orchestration** is where the earlier layers stop being a fancy password manager. Back at that first job, Steve copied values into 1Password and then SSHed into servers to update a `secrets.json`, and they had downtime from copy-paste errors and forgotten updates. Doppler's model is hub and spoke: one source of truth, synced to the native consumer. The CLI for a developer running locally, an operator syncing into Kubernetes secrets, Parameter Store or Secrets Manager for AWS Lambda. Optionally, the Kubernetes operator or webhooks redeploy workloads when a secret changes, which pairs well with change requests: propose, approve, deploy when ready.

## Rotation you can actually turn on

The **lifecycle** layer is the one Nic and Steve never reached. They talked about rotating keys but never did it, because some service somewhere had the old one in `secrets.json`. As Nic put it at Conf42 DevSecOps 2024, "you really don't want to be in a position where you're choosing between security posture and risking your uptime." With orchestration in place, rotation is just issuing a new key and saving it. He goes one step further with an integration that issues and revokes Twilio API keys on a 30-day policy, with manual rotation for emergencies, so that no human has ever handled or seen the value.

## Why should reads be audited too?

The last layer is **observability**, and it holds his sharpest line: "A secret is basically just a vulnerability". Every time one crosses the wire, the chance of a leak goes up, so a secret read matters as much as a write. With reads logged, you can answer what a departing engineer has seen, or whether a key is safe to revoke. His leak walkthrough: find a database password in the wild, search for where it's stored, check who read the current version, and get a short list, himself plus the sync bots pushing the value into Azure Key Vault and AWS Secrets Manager. With 30-day rotation, that list stays short.

## Who should watch

Platform and security engineers whose secrets live in three stores and a Slack thread, and teams that want a vocabulary for planning secrets work. If you already run central storage with automated rotation and read auditing, it will mostly confirm your setup.

## Related Conf42 talks

- Dewan Ahmed on [blocking secret commits with Gitleaks](https://www.conf42.com/DevSecOps_2024_Dewan_Ahmed_securing_gitleaks_repos_secret), from the same event.
- Rosemary Wang on [secrets handling](https://www.conf42.com/Cloud_Native_2025_Rosemary_Wang_secrets_handling_security) at Conf42 Cloud Native 2025.
- Jeroen Willemsen on [secrets management](https://www.conf42.com/DevSecOps_2021_Jeroen_Willemsen_secretsmanagement) at Conf42 DevSecOps 2021.

[Watch Nic Manoogian's talk](https://www.conf42.com/DevSecOps_2024_Nic_Manoogian_secretops_automation_workflows)

[Watch the talk on YouTube](https://youtu.be/rWoNKcoEQdo).

## Watch the talk

[The Power of SecretOps: Automating Secrets Workflows](https://www.conf42.com/DevSecOps_2024_Nic_Manoogian_secretops_automation_workflows) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
