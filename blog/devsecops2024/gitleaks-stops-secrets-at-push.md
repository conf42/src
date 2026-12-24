# Git never forgets, so stop the secret at the push

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/devsecops2024/gitleaks-stops-secrets-at-push

In short: Dewan Ahmed (Harness) at Conf42 DevSecOps 2024 on blocking secret commits with Gitleaks rules and Harness Open Source secret scanning

A revert commit does not un-leak an API key: the key is still sitting in the history for anyone who clones the repo. At Conf42 DevSecOps 2024, Dewan Ahmed, Principal Developer Advocate at Harness, shows how to catch secrets before they ever land, using the open-source scanner Gitleaks and the secret scanning built into Harness Open Source, and demos a push being rejected live.

It is a short, practical talk: a few minutes of why, a look inside a Gitleaks rule, then a demo you can repeat on a laptop with Docker.

## Why do Git repositories leak secrets so easily?

Dewan gives three reasons. Repositories are collaborative, so more hands means more chances for someone to commit the wrong file. Accidental commits are easy: you stage everything you touched locally, including the `.env` file you were testing with a database credential in it. And the number of repositories keeps growing, with public, private and open-source repos multiplied by microservices, which makes access control harder to keep tight.

His branch diagram makes the core point. A developer commits an API key on a feature branch, someone spots it and adds a commit to remove it, then another branch picks up a database credential, an SSH key and an access token, and another fix reverts them. Every one of those secrets is still in the history. Erasing Git history is hard, so the only cheap fix is the one that happens before the commit lands. That is his case for shifting left: less exposure time, less remediation work.

## What does a Gitleaks rule look like?

Gitleaks scans Git repositories, files and directories against predefined and customisable secret patterns. It is lightweight and runs locally, as a pre-commit hook or in CI/CD pipelines.

The best detail in the talk is a rule Dewan wrote himself. He contributed a Gitleaks rule for Harness personal access tokens and service account tokens, and the pull request was merged upstream. He walks through the regex: the token starts with `pat` or `sat`, then a dot, a 22-character alphanumeric segment (dashes and underscores allowed), a dot, a 24-character segment, a dot and a 20-character segment. His aside that most of us would ask ChatGPT to get the brackets right is the most honest thing anyone has said about regex. If your organisation's tokens aren't covered yet, his point is that the contribution process is straightforward, so write the rule.

## How does Harness Open Source fit in?

Harness Open Source is a single lightweight Go binary that runs locally or on a small cloud VM. It bundles a code repository, CI, CD, an artifact registry and Gitspaces, pre-configured dev environments based on dev containers (think GitHub Codespaces). Projects map roughly to GitHub orgs, each holding repositories with their own pipelines. Dewan positions it for individual developers and small teams, with the commercial Harness platform as the upgrade for governance and scale.

The demo is the payoff. He starts it with Docker on localhost port 3000, creates a project, imports the public PodInfo repository from GitHub, clones it into VS Code and adds a `config.yaml` containing a fake Harness personal access token from the harness-community lab repo. Then he flips the secret scanning toggle under the repository's security settings, which blocks commits containing passwords, API keys and tokens and is based on Gitleaks. The push fails. The log names the file, the commit ID and the detection: a generic API key.

## What doesn't it do?

Dewan is upfront about the limit. The push-time check stops new secrets; it does not go back through history. As he said at Conf42 DevSecOps 2024, "if you already have existing secrets in the repository, it doesn't scan and find and detect those." So you still need a one-off history scan, and rotation for anything already exposed.

## Who should watch

Developers and platform engineers who want a five-minute setup for push-time secret blocking, and anyone curious about how Gitleaks rules are written. Security teams who already run history scanning and vault-based workflows will find it introductory. It is a Harness developer advocate showing Harness Open Source, and the Gitleaks part works without it.

## Related Conf42 talks

- Dwayne McDaniel on [stopping secret commits with Git hooks](https://www.conf42.com/DevSecOps_2022_Dwayne_McDaniel_stop_committing_your_secrets_git_hooks) at Conf42 DevSecOps 2022.
- Nic Manoogian on [automating secrets workflows with SecretOps](https://www.conf42.com/DevSecOps_2024_Nic_Manoogian_secretops_automation_workflows), from the same event.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions) at Conf42 DevOps 2023.

[Watch Dewan Ahmed's talk](https://www.conf42.com/DevSecOps_2024_Dewan_Ahmed_securing_gitleaks_repos_secret)

[Watch the talk on YouTube](https://youtu.be/hrxhgxSOtuY).

## Watch the talk

[Securing Git Repositories: Preventing Accidental Secret Commits with Gitleaks](https://www.conf42.com/DevSecOps_2024_Dewan_Ahmed_securing_gitleaks_repos_secret) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
