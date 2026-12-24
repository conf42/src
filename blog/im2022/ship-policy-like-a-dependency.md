# Ship your policy like a dependency, with semver and Renovate PRs

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/ship-policy-like-a-dependency

In short: Chris Nesbitt-Smith (UK Government) at Conf42 Incident Management 2022 on versioning policy as code so teams can test, update and prove compliance

Writing policy in YAML instead of a Word document is not the same as treating it like software. At Conf42 Incident Management 2022, Chris Nesbitt-Smith, a consultant who has spent much of his career across UK government and large organisations, argued that most policy as code is done wrong, and showed a working fix: publish the policy as a versioned dependency, with tests and release notes, and let Renovate open the pull requests that tell every team where they stand.

## A lift full of stakeholders

He opens with an imaginary lift. A CIO who doesn't know what teams are doing or how much risk they're carrying, because changing policy is slow and hard to communicate and people go off and do their own thing. A product manager who sees the bureaucracy as designed to slow them down. A Python developer who wants to know which rules exist and which ones they can bend. And a cleaner whose instructions arrive as memos on a noticeboard, compiled into a manual that goes wrong whenever a memo is missed - the week they forgot the third-floor meeting room had become the war room, and wiped every board in it. He turns out to be the lift engineer, there because it only goes to the top floor. It's a long bit, and it lands.

## Where does policy as code go wrong?

Policy tends to be emotionally led rather than a proportionate control, which invites case-by-case exemptions and grows like case law until nobody can measure compliance. Putting it in code is the right instinct, but the detail matters. Chris Nesbitt-Smith said at Conf42 Incident Management 2022: "Throwing some curly braces or yaml at something doesn't inherently fix things."

Three failure modes stand out:

- **Secret policy.** Security teams hide the rules so an adversary can't use them, and developers reverse-engineer them by hitting the wall. That is the opposite of shifting left.
- **Half-applied deployments.** If one resource is rejected midway through a deployment, the app lands in an inconsistent state. If that causes downtime, was the policy worth more than the outage? And smart engineers start finding creative routes around the system.
- **Warnings nobody reads.** Soft-launching new rules as warnings only works if someone reads build logs of green builds, which in a working CI/CD setup nobody should need to.

## Treat it like every other dependency

His list of what policy should easily be: visible, communicable, consumable, testable, usable, updatable and measurable. The steps map onto things software teams already do.

**Make it visible**, at least inner source to employees and suppliers, open source if you're brave. Visible policy with known gaps beats downtime, workarounds and what he calls opaque legacy exemption spaghetti soup.

**Version it with semver.** His running example is a department label on every resource. Requiring the label is 1.0.0. Restricting it to a fixed list of departments is a breaking change, 2.0.0. Fixing a misspelt department name is 2.1.0. Adding a department is 2.1.1, a patch anyone can take.

**Publish it as a dependency**, the way ESLint sits in a JavaScript project, **with tests** whose passing and failing cases double as examples of good and bad. Teams run the same checks on a laptop and in CI.

**Let bots update it.** Dependabot or Renovate opens the pull request when a new policy version ships, possibly auto-merged. And once policy is a dependency, the software bill of materials work you started after Log4j (CVE-2021-44228 and friends get the obligatory memes) tells you who runs which version across the estate.

## The demo: Checkov, Kyverno and a bit of bash

He builds a real example in the policy-as-versioned-code GitHub organisation, using Terraform checked by Checkov and Kubernetes checked by Kyverno, while stressing the tools are interchangeable. The policy repo has tagged, signed releases 1.0.0 through 2.1.1 with release notes. Three pairs of app and infra repos pin different versions; Renovate's open pull requests show each one where and why it would fail the next version, so the open PRs become the compliance report. A containerised checker, held together with some bash he asks you not to judge, evaluates a repo against its pinned policy version locally or in CI.

Kubernetes admission control lets several policy versions coexist in one cluster: one cluster accepts every version, another only 2.0.0 and up, tested in CI with kind. Cloud providers' own policy engines can't be evaluated locally the same way, which he flags as an open gap where contributions are welcome.

## Policy that carries its reason

The last idea is the best one. If each policy carries the risk it mitigates, a team that wants to do something outside it doesn't need an exemption; it opens a reasoned pull request against the policy. When the risks change - a new privacy regulation, a marketing win that brings in more data - the policy moves with them. He admits the culture change behind that is a series of talks in itself, and closes with the tongue-twister from his abstract: "Purposeless policy is potentially practically pointless policy."

## Who should watch

Platform and security teams who own guardrails and are tired of exemption spreadsheets, and developers who keep hitting policies they can't see. Bring some familiarity with Kubernetes admission controllers and Terraform.

He came back to Conf42 with [pod security policy](https://www.conf42.com/Chaos_Engineering_2023_Chris_NesbittSmith_pod_security_policy). For the tooling side, pair it with [Noaa Barki on OPA, Conftest and Gatekeeper](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action) and [Ismael Hommani and Tanguy Combe on compliance as code with Cloud Custodian](https://www.conf42.com/DevSecOps_2021_Ismael_Hommani_Tanguy_Combe_compliance_as_code_cloud_custodian).

[Watch Chris Nesbitt-Smith's talk](https://www.conf42.com/Incident_Management_2022_Chris_NesbittSmith_policy_as_versioned_code)

[Watch the talk on YouTube](https://youtu.be/uYX8ffoiE5Y).

## Watch the talk

[Policy as [versioned] Code - you're doing it wrong](https://www.conf42.com/Incident_Management_2022_Chris_NesbittSmith_policy_as_versioned_code) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
