# Your org's GitHub Actions secrets are one forked PR away from leaking

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/github-actions-org-templates-and-fork-secrets

In short: Ranjan Mohan (Menlo Security) at Conf42 DevSecOps 2022 on org-wide GitHub Actions templates, scheduled reports and keeping secrets away from forks

A pull request from a fork can carry its own edited workflow file, and that workflow can read your secrets. At Conf42 DevSecOps 2022, Ranjan Mohan, Senior Security Engineer at Menlo Security, shows how he runs GitHub Actions across the 30 repositories of padaiyal, an open source organisation of Python, Java and JavaScript libraries he has built with friends for three years, and which settings stop that fork from walking off with the credentials.

It's a getting-started talk with a security engineer's priorities: half of it is templates and schedules, the other half is what not to trust.

## Where should shared workflows live?

Mohan's first question for any action: do you reuse it across repositories in the same organisation? If yes, put it in the organisation's special `.github` repository, which also holds the org profile README and the issue and pull request templates. Its `workflow-templates` folder holds his three templates: a Maven build, a Maven package publish and a Python build.

Each template comes as three files: the YAML, an SVG icon and a properties JSON with the name, description and categories. The JSON's file patterns field is the neat part: any repository containing a `pom.xml` gets the Maven build suggested automatically. Inside the template, the `$default-branch` variable is replaced with the actual default branch when someone sets it up.

He is honest about the limit. Templates make setup easy, but if the original YAML changes, he said at Conf42 DevSecOps 2022, "you would need to manually propagate the changes to all the repositories using the action."

## What does a real Java pipeline look like?

The Maven template triggers on pushes and pull requests to the default branch and runs on Ubuntu, Windows and macOS with JDK 14.0.1. The steps: checkout, a git command to pull submodules, JDK setup, a Maven dependency cache so later runs skip the downloads, Checkstyle for linting, PMD for static analysis, the JUnit tests, and JaCoCo to enforce code coverage. The pass or fail status then gates merges, which is the part that turns a pipeline into continuous integration.

## A workflow that writes its own README

His second example is a report repository. On top of push and pull request triggers it has a daily cron schedule and `workflow_dispatch` for manual runs, which he triggers live. The job installs cached dependencies, generates a report on every repository in the organisation (maintained or not, public or private, open issue counts) and commits it back as the README. The result shows the run timestamped minutes earlier. It's a handy template if you need a cheap org dashboard.

## How does a fork steal a secret?

Organisation secrets reach the runner as environment variables, which keeps them out of the repository. The catch: he opens a merged pull request that came from an outside contributor's fork, and points out that whoever controls that branch also controls the workflow file in it. They could edit it to read the secrets and send them to a server of their own.

The allow-list settings (only actions from this organisation, or from GitHub and verified creators) help, but don't stop that. The setting that does is under organisation settings, Actions, fork pull request workflows from outside collaborators. Of the three levels (approval for contributors new to GitHub, for first-time contributors, or for all outside collaborators) his recommendation is the strictest: require approval for all outside collaborators, so nothing runs until a person has looked at it.

The other one: workflow permissions. His report job needs read and write because it pushes the README. Anything that only builds should keep the default token read-only.

## Who should watch

Maintainers of open source organisations and anyone who accepts pull requests from forks into repositories with secrets. If you already have fork approvals and a read-only token, the template tricks are the new part. His links cover GitHub's starter workflows, the org report and the padaiyal Java and Python templates.

## Related Conf42 talks

- Chris Ayers on [CI/CD with GitHub Actions](https://www.conf42.com/DevSecOps_2022_Chris_Ayers_cicd_github_actions) at the same event.
- Mert Coskuner and Cenk Kalpakoglu on [securing CI/CD runners](https://www.conf42.com/Cloud_Native_2024_Mert_Coskuner_Cenk_Kalpakoglu_securing_ci_cd_runners) at Conf42 Cloud Native 2024.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions) at Conf42 DevOps 2023.

[Watch Ranjan Mohan's talk](https://www.conf42.com/DevSecOps_2022_Ranjan_Mohan_setting_up_managing_github_actions_multiple_projects)

[Watch the talk on YouTube](https://youtu.be/5q6UoQm9p3Y).

## Watch the talk

[Setting up and managing GitHub actions for multiple projects in an organization](https://www.conf42.com/DevSecOps_2022_Ranjan_Mohan_setting_up_managing_github_actions_multiple_projects) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
