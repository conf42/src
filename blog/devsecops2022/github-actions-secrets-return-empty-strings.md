# A GitHub Actions tour where the missing secret is an empty string

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/github-actions-secrets-return-empty-strings

In short: Chris Ayers (Microsoft) at Conf42 DevSecOps 2022 on GitHub Actions end to end - triggers, needs, contexts, secrets, environments, matrices and act

Drop a valid YAML file into `.github/workflows` and it simply starts running: no registration step, no "new pipeline" button. At Conf42 DevSecOps 2022, Chris Ayers, Senior Customer Engineer at Microsoft on the FastTrack for Azure team, gives a demo-driven tour of CI/CD with GitHub Actions, from YAML indentation to approvals, dynamic deployment outputs and running workflows locally.

It's an introduction, and a well-paced one. Every concept comes with a workflow from his public demo repo that he runs live.

## How does a workflow actually start?

Workflows are event driven, and the list of events goes well past push and pull request: creating a branch or tag, someone forking the repo, a project card moving, a comment, a cron schedule. His favourite is the one people forget. As Ayers said at Conf42 DevSecOps 2022, "out of the box. There's no manual way to trigger a workflow. You have to add workflow dispatch if you want to manually trigger a workflow."

Filters narrow things down further: only the main branch, only `release/**`, only v2 tags, only when JavaScript files change. A workflow holds one or more jobs, each job runs on its own runner, and jobs run in parallel unless `needs` says otherwise. In his three-job demo, job three finished first, which is exactly the point.

## What do you get on a hosted runner?

A GitHub-hosted runner is a VM with roughly two CPU cores and 7 GB of RAM in his description, on Linux, Windows or macOS, with an almost comical amount of software preinstalled: Docker, kubectl, npm and CLI tools for pretty much every cloud. The job log links to the runner image's full software list, so you can check before you install anything. Self-hosted runners have whatever you put on them.

Steps can be shell commands in bash, cross-platform PowerShell, Python or Perl, or actions from the Marketplace. He pins `checkout` to a specific commit SHA in one demo, and points out that Marketplace actions must live in public repos, so you can read the code and the open issues before trusting one.

## Variables, contexts and the secrets hierarchy

Environment variables can be set at workflow, job and step level, and the lower level wins: his "hello from" demo prints the step value over the job value over the workflow value. Expressions handle string formatting, `contains`, `endsWith`, JSON parsing and joins, and contexts expose the repo, the run, jobs, steps and secrets.

Secrets follow the same layering across organisation, repository and environment. Two details are worth the price of admission. A secret that doesn't exist comes back as an empty string rather than an error, so nobody can probe for secret names. And GitHub masks known secret values in the logs. He prefers passing secrets through environment variables rather than command-line arguments, in case something lists processes on the box, while admitting that one is a debate.

## Build once, deploy with approvals

His .NET example is the pattern he uses on every CI platform: a build job that restores, builds, tests, publishes and uploads two artifacts, the app and its infrastructure as code. Then a deploy job that `needs` build, targets an environment with a required reviewer and a main-branch-only rule, logs into Azure, deploys an ARM or Bicep template and reads the generated web app name from that step's outputs, because the name differs per environment. A known-good binary means you can redeploy without rebuilding.

He uses the older service-principal login in the demo and tells everyone to look at OpenID Connect instead, where Azure and GitHub trust each other and no password is stored at all.

Matrices get a quick tour too: one job definition fanned out to six runs across Node versions and operating systems. Container builds use the Docker login and build-push actions for Docker Hub or Azure Container Registry, with a Trivy scan before the push, and GitHub's Super-Linter covers everything else.

## Who should watch

Engineers moving to GitHub Actions from Azure Pipelines, Jenkins or GitLab, and anyone who has copied workflows without knowing why the secret came back blank. Experienced Actions users will mostly enjoy the closing tips: GitHub Skills (training courses that run on Actions events) and `act` for running workflows locally in containers.

## Related Conf42 talks

- Ranjan Mohan on [GitHub Actions across many projects](https://www.conf42.com/DevSecOps_2022_Ranjan_Mohan_setting_up_managing_github_actions_multiple_projects) at the same event.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions) at Conf42 DevOps 2023.
- Rob Earlam on [multi-cloud deployments with GitHub Actions](https://www.conf42.com/Cloud_Native_2023_Rob_Earlam_multicloud_deployments_github_actions) at Conf42 Cloud Native 2023.

[Watch Chris Ayers's talk](https://www.conf42.com/DevSecOps_2022_Chris_Ayers_cicd_github_actions)

[Watch the talk on YouTube](https://youtu.be/dZrberU3FEQ).

## Watch the talk

[CI/CD with Github Actions](https://www.conf42.com/DevSecOps_2022_Chris_Ayers_cicd_github_actions) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
