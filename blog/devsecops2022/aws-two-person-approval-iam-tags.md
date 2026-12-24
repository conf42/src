# Two-person approval on AWS, built from nothing but IAM tags

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/aws-two-person-approval-iam-tags

In short: Yoav Yanilov (Axiom Security) at Conf42 DevSecOps 2022 on control tags, a tag-based control plane that makes AWS ABAC scale and enforces two-person approval

Who in your organisation can delete a production RDS cluster? The honest answer is usually some admin role, and nobody is quite sure how well it's guarded. At Conf42 DevSecOps 2022, Yoav Yanilov of Axiom Security presents control tags, a tag-based control plane on top of AWS IAM that he and Itamar Bareket (now CTO of MobiMatter) built at Similarweb. It fixes the integrity hole in tag-based access control, and then uses the same trick to require two admins for destructive actions.

## Why is ABAC on AWS broken?

The naive service control policy denies `rds:Delete*` unless the principal carries an admin tag. Fine, until you ask who can set that tag. Without extra logic, some privileged role will eventually find an indirect path - passing a role to a Lambda, say - to tag something as admin and walk around the guard.

So every SCP needs a second statement saying only admins can tag admins. Multiply that by tens or hundreds of SCPs and you have tedious, error-prone copy-paste. Yanilov's diagnosis is a missing separation of concerns: the access control logic (who can do what, given tags) is the data plane; the tagging integrity logic (who may set which tags) is a control plane, and it should be written once.

## What are control tags?

He borrows from Unix paths. If Alice owns `/home/alice`, she can write anywhere under it but not in `/home/bob` or `/system`. Translated to IAM: every principal playing the game gets a tag `swctl/v1/meta/grant_path` whose value is its grant area, and nobody can add or remove anything under `meta`. Control tags are simply tags that start with `swctl/`.

One control tags SCP then enforces two rules: you can't touch `swctl/` tags without a grant path, and any control tag you set or remove must sit inside your grant path (with a short allow list of legacy tags like team, role and environment, so Terraform and friends keep working). Attach it to the account or OU alongside your feature SCPs, and those feature SCPs shrink to pure access control. The RDS example becomes one statement requiring `swctl/v1/admin/rds_deleter`, which anyone granted that path or a parent of it can hold.

## How do you require a second admin?

Approvals are easy in GitHub, where a pull request is a multi-step process. In the cloud, "destroying an RDS cluster is one single API request, so it either succeeds or fails," Yanilov said at Conf42 DevSecOps 2022. There's nowhere to hang an approve button.

The answer is a 2PA ticket: Alice tags Bob's role with `swctl/v1/admin/2pa/ticket` and a value of the form `by/alice/PAYLOAD/for/bob`. The live demo shows him failing to delete an S3 bucket, his co-presenter running an approval script, and the delete then succeeding. A 2PA SCP gives the ticket its guarantees:

- **Identity integrity.** Only principals tagged as identity brokers (your OIDC or SAML providers) may call `sts:SetSourceIdentity`, and source identities are sticky once set. No source identity, no 2PA tagging.
- **Anti-reflexive.** You can't issue a ticket for your own source identity.
- **Anti-forgery.** The by section must be your own identity, so CloudTrail always shows who approved whom.
- **Payload-bearing.** The payload carries a TTL. A Lambda runs every 30 minutes across the organisation and strips tickets that have expired or that claim to expire more than four hours ahead.

The data plane is then tiny: deny `s3:DeleteBucket`, `rds:DeleteDBInstance` and `rds:DeleteDBCluster` unless you hold a ticket issued for your own source identity. Pasting the same condition into the control tags SCP lets two collaborating admins step outside their grant paths, which also solves the chicken-and-egg problem of who grants the first grants.

## What are 2PA seals?

The second use case targets specific resources. A seal tag on a Secrets Manager secret lets an admin describe it but not reveal it or remove the seal without a ticket; he says that's how they store manual recovery keys. A `deny_trust_update` seal on an IAM role blocks changes to its trust policy without approval, which shuts down a whole class of privilege escalation.

Combine the two and you get the trust relay pattern: a super admin role that can only be assumed with a ticket and whose trust policy is sealed. Map it to `system:masters` in the EKS aws-auth ConfigMap, map the regular admin role to an ordinary group, and logging into the cluster as a cluster admin now takes two people. The same works for HashiCorp Vault.

He finishes with a cat-and-mouse walk-through of a compromised admin chasing a sensitive bucket: bucket policy, role assumption, trust policy edits, `kubectl` tricks and even a freshly created SAML provider all fail at a different layer. They've run it in production for more than two years with a team of more than ten admins.

## Who should watch

AWS platform and security engineers who already write SCPs and have felt the who-tags-the-taggers problem. If IAM condition keys are new to you, watch an IAM primer first; this one assumes fluency.

## Related Conf42 talks

- Josh Armitage on [red teaming AWS](https://www.conf42.com/DevSecOps_2022_Josh_Armitage_red_teaming_aws_practice_preach), from the same event.
- Joshua Arvin Lat on [pragmatic security automation in the cloud](https://www.conf42.com/DevSecOps_2022_Joshua_Arvin_Lat_pragmatic_security_automation_cloud).
- Alex Olivier on [modernizing authorization with decoupled ABAC](https://www.conf42.com/DevSecOps_2023_Alex_Olivier_modernizing_auth_decoupled_abac) at Conf42 DevSecOps 2023.

[Watch Yoav Yanilov and Itamar Bareket's talk](https://www.conf42.com/DevSecOps_2022_Yoav_Yanilov_Itamar_Bareket_aws_tags_advanced_iam)

[Watch the talk on YouTube](https://youtu.be/_BgGdrGo3Z8).

## Watch the talk

[The Power of AWS Tags (Advanced IAM Session)](https://www.conf42.com/DevSecOps_2022_Yoav_Yanilov_Itamar_Bareket_aws_tags_advanced_iam) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
