# Four YAML mistakes that took real Kubernetes clusters down

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/kubernetes-postmortems-never-trust-defaults

In short: Noaa Barki and Shimon Tolts (Datree) at Conf42 Site Reliability Engineering 2021 on lessons from 100+ Kubernetes postmortems and policy checks before deploy

A CronJob left on the default concurrency policy once produced more than 4,300 pods stuck restarting. At Conf42 Site Reliability Engineering 2021, Noaa Barki, full-stack developer at Datree, and Shimon Tolts, Datree's co-founder and CEO, turn more than 100 Kubernetes postmortems into a game show: she shows a manifest, he guesses the mistake, and each wrong answer is a real outage. The conclusion is that these failures are too easy to make for humans to catch reliably, so you should check for them automatically before deploy.

Expect a vendor angle at the end: Datree's product is an open source CLI that scans Kubernetes manifests and Helm charts. Shimon built it after a misconfiguration reached production while he ran an infrastructure engineering department of 400 engineers, and he had no good way to stop the next developer repeating it.

## What's wrong with this CronJob?

Round one is a CronJob that runs every minute with nothing unusual in it. The bug is what is not there: `concurrencyPolicy` defaults to `Allow`, so if a run fails or overruns, Kubernetes starts another one next to it. The speakers credit this one to Target: a single failing CronJob, 4,300+ restarting pods, a cluster down and a large CPU bill.

> "never ever trust the default configuration"

Noaa Barki said that at Conf42 Site Reliability Engineering 2021, with a caveat they both agree on: `Allow` exists for a reason, and a daily job may be fine with it. The point is to know what the default does before you rely on it.

## And this one, which looks correct?

Round two has the right settings in the wrong place. Zalando, an online fashion company with over 6,000 employees, had the correct concurrency configuration for a CronJob, but indented outside the CronJob spec. Kubernetes ignored it, applied the defaults, the job created thousands of pods, and the API server ran out of memory. Noaa compares it to the days before TypeScript, when one missing semicolon broke everything and nobody could see why. A human reviewer misses it; a schema check does not.

## A wildcard host, and a pod with no limits

Round three: an Ingress with the host set to `*`, which can send every request in the cluster to one container. In the speakers' telling, one developer did exactly that and took the whole cluster down, reportedly the company's first Kubernetes mistake. Their lesson is about people more than YAML: once developers own infrastructure as code, DevOps has to hand over the knowledge and the tools. As they put it, a great Java payments engineer is not automatically a Docker or Kubernetes expert, and should not have to be one to ship safely.

Round four: a harmless-looking pod with no resource limits. Blue Matador, a small startup, ran a third-party app in a pod like that, and nothing stopped it taking over the node. They point out that VMs force you to choose CPU and memory, but Kubernetes will happily schedule a pod with no limits, and some software, RabbitMQ in their example, grabs as much memory as it can by default.

Their list of who this has happened to includes Google, Spotify, Datadog and Toyota. It can happen to anyone.

## How do you stop the next one?

Three steps. Define your policies, and decide which apply to which workloads, since a frontend is not a batch job. Run them on every change: pre-commit hooks, local runs, CI. Developers already run `npm test` before pushing, so this feels familiar. Then manage the policies centrally, because 500 repositories should not need 500 pull requests when you upgrade Kubernetes.

The tools they compare:

- **OPA Gatekeeper**: an admission webhook in the cluster, with policies written in Rego. It protects production but finds problems only at the end of the line.
- **Conftest**: also OPA and Rego, but it tests any structured file (YAML, JSON, Dockerfiles) locally or in CI, like unit tests for manifests. Policies can be pushed to and pulled from a Docker registry. You write all the rules yourself.
- **Datree**: works in CI or locally like Conftest, ships with predefined rules and rule packs, supports custom rules in YAML or Rego, and adds central management.

## Who should watch

Platform teams handing Kubernetes to application developers, and anyone who has typed `kubectl apply` and hoped. It is quick and funny, and the four examples make good onboarding material.

Noaa went deeper on the policy tools in [Open Policy Agent, Conftest and Gatekeeper in action](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action). See also [Ara Pulido on policy as code with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) and, from the same conference, [Itiel Shwartz on troubleshooting Kubernetes independently](https://www.conf42.com/Site_Reliability_Engineering_2021_Itiel_Shwartz_troubleshoot_K8s_independently).

[Watch Noaa Barki and Shimon Tolts' talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Noaa_Barki_Shimon_Tolts_100_Kubernetes_Post_Mortems)

[Watch the talk on YouTube](https://youtu.be/ah0DJT5DYJM).

## Watch the talk

[What we learned from reading 100+ Kubernetes Post-Mortems](https://www.conf42.com/Site_Reliability_Engineering_2021_Noaa_Barki_Shimon_Tolts_100_Kubernetes_Post_Mortems) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
