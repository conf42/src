# One engineer, six weeks, a whole R&D org moved from Bitbucket to GitLab

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/sre2022/bitbucket-to-gitlab-in-six-weeks

In short: Hila Fish (Wix) at Conf42 Site Reliability Engineering 2022 on running a solo SCM migration like a real project - plan, milestones, training, handoff

Engineers learn to write code; nobody teaches them to run a project end to end. At Conf42 Site Reliability Engineering 2022, Hila Fish, Senior DevOps Engineer at Wix, described how, at a previous employer, she moved an entire R&D department's code from Bitbucket Cloud to self-hosted GitLab on her own in a month and a half - planning, implementation, training and handoff included - and turned it into a set of project management habits any engineer can steal.

The twist that shaped everything: she had told the company she was leaving before the project started, and they asked her to do it anyway. So the documentation had to be good enough that nobody would need to call her.

## Ask three questions before planning

Pre-planning was three questions. What is the deadline? Why are we migrating - on-premise to cloud, SaaS to self-hosted, or something internal? Any limitations? That last one decides real choices: GitLab ships as Omnibus for VMs or a Helm chart for Kubernetes, and a company with no Kubernetes should not adopt Kubernetes and a new SCM at once. "A goal without a plan is just a wish," Fish said at Conf42 Site Reliability Engineering 2022.

## Turn the plan into milestones managers can read

A high-level plan is for the person doing the work; managers want milestones and dates. Hers ran roughly from early June to mid July:

1. Terraform code for dev and production GitLab projects (dev for testing upgrades and letting people play).
2. A dedicated slot for networking troubleshooting, because another team owned the network and other teams are potential bottlenecks.
3. GitLab up and running: DNS, certificates, SAML.
4. First bare repo migration with GitLab's Bitbucket importer.
5. Backups, restores and monitoring - full system, repo and branch restores tested, with her own step-by-step restore procedure because the docs were thin.
6. Second repo migration with the Jenkins pipeline working end to end.
7. Training, gradual login and continuous migration, team by team.
8. Migration done, documentation and handoff.

The largest back-end repo took several hours to import in a dev test, and nobody could push to Bitbucket during a migration, so she ran it on the Israeli weekend, Friday and Saturday. A happy Sunday followed.

One planning doc held everything: first steps, out-of-scope to-dos, a read-more list for later, audit considerations, known issues, an access map of inbound and outbound connectivity, the LDAP groups, and a repo tracker her manager added to ease his mind.

## Communicate more than feels necessary

Working alone made status updates the job. Weekly meetings, ad hoc ones for blockers, Jira tickets for everything including requests to other teams so they could work in parallel. She brought R&D team leads into the folder structure decision, since permissions were set per folder and they own the code, because she wanted them on board rather than handed a decision from outside.

## Read the docs, then write better ones

GitLab was new to her, so documentation drove decisions: a non-default database version that would allow the upgrade path to version 14, and high availability left off because it was not yet GA, with a comment in the Terraform code to turn it on later. Monitoring for the Kubernetes deployment was not built in, so she wrote dashboards and alerts herself. A limits issue her team raised even changed GitLab's official documentation.

For R&D: a training session (pull requests are merge requests now), a dev instance to practise on, an onboarding doc for repointing local clones, and a Slack channel with known GitLab issues pinned. For her own team: documentation covering upgrades, certificates, SAML and what to send GitLab support to skip the ticket ping-pong.

## Who should watch

Any engineer handed a migration with a deadline and no project manager. The GitLab specifics are a bonus; the milestone plan is the takeaway.

## Related Conf42 talks

- Kazuki Higashiguchi on [joining the operational work of a DevOps team](https://www.conf42.com/Site_Reliability_Engineering_2022_Kazuki_Higashiguchi_join_operational_works_devops_team), also at SRE 2022.
- Mohamed Najaaf on [leveling up developers with GitLab](https://www.conf42.com/Platform_Engineering_2025_Mohamed_Najaaf_developer_gitlab_level) at Conf42 Platform Engineering 2025.
- Peter O'Neill on [securing terraform apply with Open Policy Agent](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent).

[Watch Hila Fish's talk](https://www.conf42.com/Site_Reliability_Engineering_2022_Hila_Fish_migrating_entire_rd_scmbitbucket_gitlab)

[Watch the talk on YouTube](https://youtu.be/QTETuso5wxA).

## Watch the talk

[A One Woman Show of Migrating an Entire R&D SCM From Bitbucket to GitLab](https://www.conf42.com/Site_Reliability_Engineering_2022_Hila_Fish_migrating_entire_rd_scmbitbucket_gitlab) at Conf42 Site Reliability Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
