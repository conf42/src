# Kubernetes cuts your inner loop from 70 iterations a day to 40

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/kubernetes-inner-loop-70-to-40-iterations

In short: Edidiong Asikpo (Ambassador Labs) at Conf42 Kube Native 2023 on the slow Kubernetes inner dev loop and closing it with Telepresence intercepts

Moving to Kubernetes quietly takes away about 30 code iterations a day from every developer. At Conf42 Kube Native 2023, Edidiong Asikpo, Developer Advocate at Ambassador Labs and CNCF ambassador, lays out the arithmetic of the inner dev loop, compares local and remote development honestly, and then shows the middle path with Telepresence, the CNCF tool Ambassador Labs maintains. Expect a vendor demo, but one built on a problem every Kubernetes team recognises.

## Where do the 30 lost iterations go?

The talk splits developer experience into the inner loop (code, build, test, until you are happy enough to push) and the outer loop (merge, canary, deploy). Cloud native changed both: more steps in the inner loop, and developers dragged into the outer one.

The worked example: six hours of coding a day and a five-minute loop. Three minutes writing code, one building and reloading, one checking the change, ten to twenty seconds committing. That gives about 70 iterations a day, and the only tax is the commit. Containerise the same workflow and every change now waits to be built into an image, pushed to a registry and deployed to a cluster before you can see it. Iterations drop from 70 to 40.

The usual reaction is to treat the wait as a break: "let me go grab a cup of coffee. Let me quickly watch like a Netflix episode while my code is containerizing." The cost spreads further than the developer. Frontend engineers wait for backend previews on a shared environment or code against mocks; backend engineers wait for CI/CD to deploy before they know their change works; releases slow down, and users sit with bugs longer.

## Local or remote: pick your pain

Running everything locally keeps breakpoints, hot reload and fast logs, and it costs nothing in clusters. But the mock API scripts must stay current across a whole team (stale mocks are how bugs reach production), and the laptop turns into a space heater. Remote development fixes the maintenance and the temperature, since CI keeps shared dependencies fresh, but every developer needs a cluster, the build-push-deploy loop is back, and so are the 40 iterations.

## What is the remocal option?

Telepresence connects a laptop to a cluster with a two-way proxy. You run only the service you are changing locally; everything else stays in a shared cluster. That combines low cost, low maintenance, a normal laptop temperature and a fast loop, which Ambassador Labs calls remocal development.

There are two intercept modes. A global intercept sends all traffic for a cluster service to your local copy. A personal intercept only reroutes requests that carry a specific HTTP header, so colleagues on the same shared cluster keep hitting the real service. Under the hood a sidecar agent next to the service checks each request and hands matching ones to the traffic manager, which forwards them to the laptop.

## The demo, step by step

The demo app, Edgycop, has a data processing service that the presenter owns, a very large Java service owned by another team (no code access) and a very large data store holding years of critical test scenarios. Neither of the large ones fits on a laptop.

- `telepresence connect` merges the laptop's routing table and DNS with the cluster, so the Java service answers to its cluster DNS name with no port-forwarding.
- The local data processing service starts on port 3000 with `python3 app.py`.
- `telepresence intercept` on that service with port 3000 creates a global intercept: the web app's colour flips from green to blue, served from the laptop.
- `telepresence leave`, then a personal intercept with an HTTP header: the page stays green until a browser header extension adds the key-value pair.
- Change blue to orange in the code, save, reload, and the change is live in the cluster flow. No image built.

A customer before-and-after follows: from running every microservice locally to running one, and from code-build-push-deploy-wait-test to code-intercept-test. The company is not named and no numbers are given.

## Who should watch

Developers on teams where a one-line change still means waiting for an image build, and platform teams weighing shared dev clusters against per-developer ones. If you already use Telepresence, Skaffold or Tilt daily, the iteration arithmetic is the reusable part: it is a good slide to show a manager.

## Related Conf42 talks

- Anita Ihuman on [mirroring production to your local machine](https://www.conf42.com/Kube_Native_2024_Anita_Ihuman_local_machine_mirror_dev_environment) at Conf42 Kube Native 2024.
- Matan Cohen on [local Kubernetes development with Skaffold and Helm](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development).
- Natalie Lunbeck on [ephemeral environments](https://www.conf42.com/Cloud_Native_2024_Natalie_Lunbeck_ephemeral_environments).

[Watch Edidiong Asikpo's talk](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap)

[Watch the talk on YouTube](https://youtu.be/onIYaGTZSSI).

## Watch the talk

[Closing the Developer Experience Gap of Kubernetes Development](https://www.conf42.com/Kube_Native_2023_Edidiong_Asikpo_closing_developer_experience_gap) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
