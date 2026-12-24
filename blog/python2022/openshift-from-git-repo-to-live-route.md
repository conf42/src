# Kubernetes is an API to compute, and OpenShift ships the rest

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/openshift-from-git-repo-to-live-route

In short: JJ Asghar (IBM) at Conf42 Python 2022 on taking a tiny Flask app from a GitHub repo to a live OpenShift route with webhook-driven rebuilds

Most Python developers who end up on Kubernetes want the shortest path from a git repo to a URL, and as little YAML as possible. At Conf42 Python 2022, JJ Asghar, Developer Advocate at IBM, gives a fast vocabulary tour of containers, Kubernetes and OpenShift, then deploys a one-file Flask app to OpenShift from the web console in a few clicks, with a GitHub webhook that rebuilds it on every push.

It is an intro talk and says so: the goal is to get your developers to focus on code, not the cluster. If you already run production clusters, the demo will feel familiar. If you are the Python person who just inherited a namespace, it is a friendly half hour.

## What is Kubernetes, in one sentence?

JJ's mental model is the most useful thing in the talk. Kubernetes is not a platform you learn piece by piece; it is a thing you hand a declaration to, and it goes and runs your pods somewhere on its nodes.

"If you anchor your thoughts and kind of build up your knowledge around that simple concept where all Kubernetes is, is an API to compute, everything else kind of just falls into place," JJ Asghar said at Conf42 Python 2022.

From there he builds up the pieces in order. Containers follow the OCI spec, so whether you build with Docker, Podman or Kaniko, the image runs anywhere with a container runtime. The smallest unit Kubernetes actually knows about is the pod, not the container, and a deployment keeps the requested number of replicas running. KubeDNS gives services internal names. Namespaces let you slice one cluster into your app and my app, or dev, QA and prod, which also means UAT no longer lives on a machine under someone's desk.

## Why OpenShift instead of plain Kubernetes?

Upstream Kubernetes is deliberately small: it orchestrates containers, and security, ingress and the rest are your job. OpenShift is Red Hat's opinionated, supported distribution on top. JJ's pitch is buy versus build: you get the integration work done and enterprise support behind it, at the price of some strong opinions.

Two OpenShift features carry the argument. Projects extend namespaces with real RBAC (tie them to Active Directory groups so devs reach payment-dev and only ops reach payment-prod), and they are cheap enough to use like git feature branches: spin one up, push code, test, merge, delete. Routes replace hand-maintained Ingress YAML, which he calls the hardest thing in Kubernetes to understand and which grows unruly once you pass 30 or 40 services.

He also name-checks the ecosystem you will meet next: Helm as the package manager (a GitLab install is one chart), Istio for the service mesh (wait until you are comfortable before going there), and Knative for scale-to-zero serverless on your own cluster.

## The demo: from repo to route

The app is a few lines of Flask from his cloud-native Python example repo. In the OpenShift developer view he creates a project, picks "from git repository", and pastes the URL. OpenShift detects a Python app, builds it on a Universal Base Image (Red Hat's minimal image, which he compares to Alpine), creates the deployment and service, and ticks a box to expose a public route. The image lands in OpenShift's built-in registry, so the code never leaves the cluster.

The part that sold him on OpenShift is the build webhook. Every build config comes with a webhook URL; paste it into the GitHub repo's webhook settings, edit the app's text, commit to main (he tells you not to do this in real life), and a new build starts on its own. The rollout spins up the new pod before killing the old one, and liveness and readiness checks keep users from seeing the gap.

The whole thing takes about 20 minutes on screen, including a wait for the build that he fills with Jeopardy music.

## Who should watch

Python developers new to containers who want the words (pod, namespace, route, build config) attached to something they can click. Teams weighing upstream Kubernetes against a supported distribution get a candid buy-versus-build framing from someone at IBM. Platform engineers can skip it.

## Related Conf42 talks

- Moshe Zadka on [Python sidecars for Kubernetes pods](https://www.conf42.com/Python_2022_Moshe_Zadka_side_cars), from the same event.
- Yshay Yaacobi on [instant self-contained development environments](https://www.conf42.com/Python_2022_Yshay_Yaacobi_instant_selfcontained_development_environments).
- Abhimanyu Selvan on [a production-ready Kubernetes cluster in 10 minutes](https://www.conf42.com/DevOps_2023_Abhimanyu_Selvan_productionready__kubernetes_cluster_in_10).

[Watch JJ Asghar's talk](https://www.conf42.com/Python_2022_JJ_Asghar_deploying_simple_app_kubernetes_openshift)

[Watch the talk on YouTube](https://youtu.be/t6r3SgK-bDQ).

## Watch the talk

[Deploying a simple Python app to Kubernetes/OpenShift](https://www.conf42.com/Python_2022_JJ_Asghar_deploying_simple_app_kubernetes_openshift) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
