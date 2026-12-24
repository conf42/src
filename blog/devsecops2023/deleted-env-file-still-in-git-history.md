# Deleting the .env file doesn't delete the password

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/deleted-env-file-still-in-git-history

In short: Daniel Oates-Lee (Punk Security Limited) at Conf42 DevSecOps 2023 on why leaked secrets live on in git history, and rotating, not rewriting

Daniel Oates-Lee, Director and DevSecOps Evangelist at Punk Security, showed at Conf42 DevSecOps 2023 how a secret committed once stays in git for good, and why the fix is to scan in two places and rotate the secret, not to rewrite history. He closes with a live demo of secretMagpie, Punk Security's open source tool for finding secrets across every repo you own before you switch on scanning in CI.

He came to DevSecOps via development, systems operations and pen testing, and it shows: the talk is built on incidents, not checklists.

## What actually goes wrong?

The opening story is the one people remember. A consultancy pushed a web app with its AWS keys in it on the Friday before a bank holiday. An attacker found the keys, spun up a crypto-mining farm and ran up thousands. The team rotated the key but added no detection, and on the next bank holiday weekend did it again and got hit twice as hard.

Oates-Lee splits the problem into secrets that should be public but carry too many permissions, and secrets that should never be there at all: .env files, Terraform tfvars, database passwords in config, API keys, tokens, and private keys. He once saw an NGINX container's private TLS key pushed to a public repo. Even the managed ones can leak into logs and traces, be used to escalate privileges, or be borrowed by an insider. One investigation ended with a developer using a production database password to dump production data into a test environment.

## Why doesn't removing it work?

He walks the junior-developer scenario: admin/admin committed to main with the message `add creds`, spotted, replaced with a placeholder in a commit called `removed password`. The password was never rotated, so anyone who clones the repo goes back one commit and logs in. Doing it on a feature branch doesn't save you: a standard merge keeps the history, and even with a squash merge, the old commit can be pulled out if you know its hash.

To show how easy the attacker's side is, he searches GitHub commits for `remove aws keys` live and gets around 15,000 recent results. His estimate: "bad guys can on average probably find an AWS key that's been uploaded within five to ten minutes," Oates-Lee said at Conf42 DevSecOps 2023.

## How should you defend?

- **Scan twice.** A pre-commit hook on the developer's machine, and the CI pipeline as backup, because developers can and do disable hooks. Scanning on every push is enough; rescanning on the pull request adds little.
- **Rotate, don't rewrite.** Once a secret is pushed, record what happened, rotate it, and check no other repo or app uses it.
- **Ticket every finding.** Raise it automatically into a security backlog so rotation is tracked. Not as punishment, he stresses, but as proof the team took it seriously.
- **Move secrets into a vault.** AWS SSM Parameter Store via assumed roles, or Argo CD pulling from a vault at deploy time. Vaults give you audit logs of who read what, alerts on unusual access, and make frequent rotation (even on every release) practical.

Tool options he lists include Gitleaks, TruffleHog, GitGuardian and the built-in scanning in GitHub, GitLab and Azure DevOps.

His best adoption story: a team building software for the NHS insisted it didn't write vulnerabilities and fought pipeline scanning. Two days after Gitleaks went in, they complained it was blocking deploys with false positives. It had caught a production AWS key in code headed for the development environment. The scanning stayed.

## secretMagpie in practice

secretMagpie runs Gitleaks and TruffleHog together, because they find different things, across a GitHub or Azure DevOps organisation, GitLab, Bitbucket or a local path. It defaults to scanning 20 branches per repo, configurable, and outputs CSV, JSON or a filterable HTML report where you mark findings as confirmed, rotated or false positive. Against OWASP's deliberately leaky WrongSecrets repo, the demo found 536 secrets, 200 unique, including private keys, AWS and GCP keys. He recommends using it as a one-off audit to tune your CI scanner, not as the CI scanner itself.

## Who should watch

Anyone about to roll out secret scanning across an existing estate, and anyone who still believes deleting the file fixed it.

Related Conf42 talks:

- Dwayne McDaniel on [detecting honeytokens](https://www.conf42.com/DevSecOps_2023_Dwayne_McDaniel_detecting_honeytokens) at the same event.
- Kenneth DuMez on [static shared secrets in GitHub Actions](https://www.conf42.com/DevOps_2023_Kenneth_DuMez_static_shared_secrets_github_actions).
- Alex Soto on [keeping Kubernetes secrets secret](https://www.conf42.com/DevSecOps_2023_Alex_Soto_kubernetes_secrets_secret), also at Conf42 DevSecOps 2023.

[Watch Daniel Oates-Lee's talk](https://www.conf42.com/DevSecOps_2023_Daniel_OatesLee_git_secrets_repos)

[Watch the talk on YouTube](https://youtu.be/QxU3Bh_QUYc).

## Watch the talk

[Git those secrets out your repos!](https://www.conf42.com/DevSecOps_2023_Daniel_OatesLee_git_secrets_repos) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
