# Kubernetes policy that runs on your laptop, in CI and in the cluster

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/cloud2022/kubernetes-policy-from-laptop-to-cluster

In short: Noaa Barki (Datree) at Conf42 Cloud Native 2022 on enforcing Kubernetes policy with OPA, Conftest, Gatekeeper and Argo CD, from local test to cluster

One missing memory limit is enough to take every node in a cluster out of memory. At Conf42 Cloud Native 2022, Noaa Barki, Developer Advocate at Datree, walked through the policy-enforcement stack that stops that kind of mistake: Open Policy Agent as the engine, Conftest on the laptop and in CI, Gatekeeper inside the cluster, and Argo CD to make Git the only way in. Her takeaway: validate Kubernetes resources like source code, as early as possible, and then treat the policies themselves as something that has to be managed.

## Which manifest would you deploy?

She opens with a game: two manifests side by side, pick the safe one. A CronJob with `concurrencyPolicy` set to allow, so failed runs pile up instead of being replaced; she tells the story of Target, whose one failing CronJob created thousands of constantly restarting pods and pulled a few hundred CPUs into the cluster. A CronJob where the right setting sat in the wrong place in the YAML, which she says took Zalando's API server down. A pod with no memory limit, the Blue Matador story. The point of the quiz is that all three look harmless in review.

Noaa Barki said at Conf42 Cloud Native 2022: "Trust me, nobody is immune to Kubernetes misconfiguration." Before Datree launched, she says, the team read more than 100 Kubernetes failure stories, and the pattern behind them was missing policy enforcement.

## Why the CI check should also be a local test

Her two beliefs are shift left and GitOps: every config file goes through CI exactly like application code. The less obvious argument is cultural. If the policy check runs as a local testing library, developers use it the way they already use unit tests: run it on their machine, open a pull request, expect CI to run it again. That lets the DevOps team hand responsibility to developers instead of guarding every manifest themselves.

## OPA is the engine, Conftest makes it usable

OPA is a general-purpose policy engine that decouples policy decisions from the services that enforce them. You can embed it as a Go package or run it as a daemon and query it over HTTP with JSON input. Policies are written in Rego, which she notes is inspired by Datalog.

For Kubernetes, raw OPA is a lot of work. Noaa Barki said at Conf42 Cloud Native 2022: "And I do enjoy crossfit training and I do enjoy heavy lifting, but not when it comes to my Kubernetes cluster."

Conftest is the lighter option: write Rego rules (her examples block running as root and require an app label on every deployment), put them in a `policy` folder, and run `conftest test` against your files. It handles JSON, XML, Dockerfiles and YAML, and it can push and pull policy bundles to a Docker registry, which is how her GitHub Actions example shares one policy set across repos.

## CI is not enough while kubectl exists

Anyone with cluster access can still run `kubectl apply` and skip the pipeline. Gatekeeper closes that gap: it is a validating admission webhook, so every create, update or delete goes through OPA before it reaches etcd. Policies live in a ConstraintTemplate CRD with the Rego inside, and a separate Constraint says which kinds it applies to; her example requires an owner label on every namespace.

The cost is duplication. The same rule now exists as a Rego file for Conftest and as a ConstraintTemplate for Gatekeeper, across many repositories. Rego itself gets hard once a rule needs ranges, unit checks or comparisons across files, so her advice is to start from policies someone has already written.

## Or make Git the only door

The alternative to guarding the cluster is to stop people writing to it. With Argo CD, the cluster pulls from a Git repository and overrides manual changes when it drifts, so a separate GitOps repository (config apart from application code) becomes the single source of truth. Run Conftest in that repository's CI and policy enforcement covers everything that can reach production.

She ends on centralised policy management: who may change a policy, which ones fail most, and whether developers know how to fix a failure. Git and email do not answer those. That is where she brings in Datree's open-source CLI, which ships built-in rules for Kubernetes and Argo CD, runs locally, in CI or as a pre-commit hook, and checks each file in three steps (valid YAML, valid Kubernetes or Argo CD resource, policy). The final section is a pitch for her employer's tool; the first three quarters are a vendor-neutral tour.

## Who should watch

Platform and DevOps engineers about to roll out policy as code for Kubernetes, and anyone deciding between CI checks, admission control and GitOps. It is an overview with configuration examples, not a Rego tutorial.

## Related Conf42 talks

- Ara Pulido on [policy as code with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.
- David Melamed on [Open Policy Agent as a control engine](https://www.conf42.com/Cloud_Native_2022_David_Melamed_open_policy_agent_control_engine) at the same event.
- Reza Ramezanpour on [Kubernetes security policy design](https://www.conf42.com/Cloud_Native_2023_Reza_Ramezanpour_kubernetes_security_policy_design_top10) at Conf42 Cloud Native 2023.

[Watch Noaa Barki's talk](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action)

[Watch the talk on YouTube](https://youtu.be/1F5sGy3ONW4).

## Watch the talk

[Deep-dive into Open Policy Agent + Conftest + GateKeeper: Kubernetes Policy in Action](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
