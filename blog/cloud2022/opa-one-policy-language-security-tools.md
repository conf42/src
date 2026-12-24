# One Rego policy gate for every security scanner in your pipeline

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/opa-one-policy-language-security-tools

In short: David Melamed (Jit) at Conf42 Cloud Native 2022 on Open Policy Agent as a single decision point for SAST, secrets, SCA and DAST results in CI

Four security scanners in CI means four config formats and four ideas of what failing means. At Conf42 Cloud Native 2022, David Melamed, co-founder and CTO of Jit, shows how to collect all of their output and let Open Policy Agent decide, from policies written once in Rego and kept in a central repository, whether a pull request passes.

"But what if there was a way to write simple policies using a single language for all your security tools?" David Melamed said at Conf42 Cloud Native 2022. The rest of the talk is that idea, built and run.

## What is OPA, in two examples?

Open Policy Agent is a cloud native, open source policy engine meant to unify policy enforcement across the stack: API gateways, message brokers, the Kubernetes API server, CI/CD. You write policy in Rego, a declarative language, and services offload the decision to OPA through an API. Main uses: authorization, SSH access, admission control and data filtering.

His first example is classic authorization. A salaries service receives a request from user1, asks OPA, and OPA combines the input, a role mapping (user1 is an employee, user2 an admin) and a policy saying only admins see salaries. Answer: deny.

The second moves the same idea to security results. Bandit, a Python SAST tool, writes JSON with totals per severity. A Rego rule says deny if high severity is above zero. The sample report has four highs, so the test fails.

## What does the pipeline do?

The demo app is a tiny Python serverless function that returns the current time, defaulting to Berlin unless you pass a time zone, run locally on LocalStack through docker-compose. The GitHub Actions workflow triggered by a pull request has four scanner jobs and one policy job:

- **SAST with Bandit**, an open source Python tool with 35 built-in rules, output saved as a JSON artifact.
- **Secrets with Gitleaks**, which knows many well-known secret patterns (GitHub personal access tokens, Slack tokens, AWS keys) and also searches Git history, for the secret you committed and then forgot.
- **Dependency checks with OWASP Dependency-Check**, with its own vulnerability database cached between runs.
- **DAST with OWASP ZAP**, which needs the app deployed to LocalStack inside CI first, then attacks the resulting URL; it handles web apps and APIs via OpenAPI or Swagger definitions.
- **Policy evaluation**: pull the policies from the central repo, download the artifacts, and run conftest, which uses OPA under the hood, against each report.

The policies are deliberately simple. The SAST package has two rules: no medium and no high findings. The secrets package fails on any secret in the serverless YAML file, and on any finding whose rule is the AWS access token. That second one is the useful pattern: if a scanner is noisy, a policy can fail only on the findings you care about.

He first runs the whole workflow locally with act, the local runner for GitHub Actions: two tests, one pass and one fail, because Bandit found a medium severity issue. The same thing happens on GitHub in the PR.

## Why centralise the decision?

One language, one decision point, and policies that differ by context without reconfiguring every tool; some repos are more critical than others. Rego packages can grow more complex rules, and OPA can even make HTTP calls to other services if a decision needs more data. Jit builds this into its platform as part of its security plans, which he mentions at the end.

## Who should watch

Teams already running several scanners who are tired of tuning each tool's pass and fail settings, and anyone curious what OPA looks like outside Kubernetes admission control.

## Related Conf42 talks

- Aviram Shmueli, his co-founder, on [five open source security tools](https://www.conf42.com/Cloud_Native_2022_Aviram_Shmueli_5_open_source_security_tools), from the same event.
- Noaa Barki on [OPA, conftest and Gatekeeper](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action), also from the same event.
- Peter O'Neill on [securing terraform apply with OPA](https://www.conf42.com/Site_Reliability_Engineering_2022_Peter_ONeill_terraform_apply_secured_open_policy_agent) at Conf42 SRE 2022.

[Watch David Melamed's talk](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine)

[Watch the talk on YouTube](https://youtu.be/UPyOCjyT7Qs).

## Watch the talk

[Open Policy Agent as a Control Engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
