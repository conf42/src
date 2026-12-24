# The one-line Helm change that deleted a security sidecar in prod

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/im2023/one-line-helm-change-deleted-a-sidecar

In short: Paige Cruz (Chronosphere) at Conf42 Incident Management 2023 on the config change that passed every environment except production

A one-line logging change sailed through local testing, a PR review, acceptance and an overnight bake in staging, then took the whole site down in production. At Conf42 Incident Management 2023, Paige Cruz, Senior Developer Advocate at Chronosphere, tells the story of the first production incident she caused as a senior SRE, how a diff of rendered manifests found the cause, and how she turned the outage into the best Kubernetes lesson her company ever got.

Her conclusion is the title: there's no place like production, however many environments come before it.

## How did a logging tweak take down a whole site?

The setting was a 13-year-old cannabis platform connecting consumers with dispensaries: a marketplace with live inventory, delivery, ads and point-of-sale systems. Cruz had held the pager for years without ever causing an incident, while closing out a Kubernetes migration, starting a CI/CD migration and watching about 80% of her department leave.

The target was Traefik, one of two proxies routing traffic. Its logs were unstructured, so they couldn't be indexed, queried or graphed. She wanted structured JSON logs she could filter by path, remote IP, referer or router name. The change lived in Helm configuration, though the team didn't run Helm itself: charts were rendered into raw Kubernetes YAML and handed to an Argo CD app of apps, which pointed at the individual Argo application that synced to the clusters.

The plan was careful. Local testing, a heads-up to developers, review from the most tenured engineer on the team, acceptance (monitored mostly by the scream test: if nobody screams, it's fine), staging overnight, and a quiet slot for production. The deploy went green. Minutes later the incident channel lit up with alerts from teams across the stack.

## Roll back first, believe later

She was sure it couldn't be her change, so she muted the channel; she wasn't primary on call. Then the primary, who had also reviewed her PR, sent a DM saying he thought it was her Traefik change and asking her to roll it back. She hit revert without needing to be convinced, joined the call, said so, and the graphs recovered quickly. Mitigation doesn't need a root cause.

Two details from the aftermath stand out. Several engineers messaged her to praise her bravery for owning the change, which she read as a sign of a cultural problem with on-call. And she didn't blame herself, crediting the learning-from-incidents community: she had taken every precaution, and anyone else making that change would have hit the same wall.

## Spot the difference, hard mode

The investigation came down to rendering the Helm charts into raw Kubernetes manifests for each environment and diffing them, which she calls face-palmingly simple in hindsight. Only production was missing a component: a security sidecar in the Traefik pod that vetted requests on their way in. Her one line, added to an environment-specific values YAML in the hierarchy, had overwritten the block defining that second container. Nothing warned her along the way.

None of the parts is hard on its own: YAML, Go templates, Kubernetes, application definitions, the Argo app of apps pattern. The trouble is how they are layered and point at each other.

## How to spend an outage's attention

The next morning everyone wanted to know what happened, and she treated that attention as a gift. The retro document traced every step from Helm template to manifest to Argo application to app of apps, written so anyone in the company could follow it. She took it, plus a life-of-a-request diagram, to the backend chapter, the frontend chapter and SRE study time. For a Ruby, Node and Elixir shop new to Kubernetes she spelled out Go templating quirks, the precedence of Helm values files and what actually happens when a PR merges. The diagram was the hit: some engineers were seeing the request path end to end for the first time.

For leaders, a metaphor answered what happened before anyone asked how. Her PR amounted to "taking out the front door of our house and replacing it with a brick wall," as Paige Cruz said at Conf42 Incident Management 2023: nobody could get in, while those already inside could still talk to each other.

## Who should watch

Anyone running GitOps on layered config, and anyone writing their first incident review after causing the incident. It's a story talk, funny and honest, with the technical lesson in the diff.

## Related Conf42 talks

- Utibeabasi Umanah on [GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd) at Conf42 Kube Native 2022.
- Julie Gunderson on [postmortems, continuous learning and blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Christine Yen on [observability for features built on LLMs](https://www.conf42.com/Incident_Management_2023_Christine_Yen_sre_observability_building_llms), also at Conf42 Incident Management 2023.

[Watch Paige Cruz's talk](https://www.conf42.com/Incident_Management_2023_Paige_Cruz_no_place_like_production)

[Watch the talk on YouTube](https://youtu.be/9zg5w8AZQj8).

## Watch the talk

[There's No Place Like Production](https://www.conf42.com/Incident_Management_2023_Paige_Cruz_no_place_like_production) at Conf42 Incident Management 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
