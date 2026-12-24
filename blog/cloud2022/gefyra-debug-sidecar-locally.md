# Breakpoints in a Kubernetes sidecar setup, from your laptop

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/cloud2022/gefyra-debug-sidecar-locally

In short: Michael Schilonka (Unikube) at Conf42 Cloud Native 2022 on Gefyra, debugging a FastAPI app behind an OAuth2-Proxy sidecar in Kubernetes from local VS Code

The bug only happens in Kubernetes, because only Kubernetes has the sidecar that sets the header your code chokes on. At Conf42 Cloud Native 2022, Michael Schilonka, Managing Director at Unikube, shows how Gefyra lets you run the container on your laptop as if it lived in the cluster's namespace, intercept the real traffic, and hit a breakpoint in VS Code.

## What is Gefyra for?

His team built it to let developers work against Kubernetes from day one instead of a docker-compose approximation of production. They had used Telepresence 2 for a while and were not satisfied with its features and approach, so they wrote their own.

The goal is to keep the tools developers already use: their IDE, hot reloading, the source tree mounted into the dev container, overridden environment variables, an interactive shell, easy logs, and a debugger attached to the container under development. Gefyra creates a dedicated Docker network on your local host and, through a sidecar that carries a VPN connection to the cluster, makes the local container behave as if it ran inside a Kubernetes namespace.

## What is the demo setup?

A local k3d cluster, brought up with Getdeck, another of their open source tools, which pulls five sources together (Helm charts, plain YAML and the demo app) plus the Kubernetes dashboard. Inside:

- **Keycloak** as the identity provider, with a realm, an OAuth2 client and a test user.
- **OAuth2-Proxy** as a sidecar in the same pod as the app, so every request is authorised before it reaches the backend, and the backend never has to implement the login flow.
- **A FastAPI backend** on port 8155, the container Gefyra will take over.

The sidecar pattern scales the pair together: every replica gets a proxy and an app. Logging in through the OpenID Connect flow works, then requesting an item returns an HTTP 500.

## Where was the bug?

In a classic anti-pattern: an if/else that behaves differently when an access token is present. Locally there is no token, so the dev path never touches it. In the cluster the sidecar forwards the token and the code reads it, and blows up.

The Gefyra flow is four commands. Up installs the operator and local infrastructure. Run starts a container from the same image in the right namespace, here with the working tree mounted, debugpy waiting on port 5678 and Uvicorn started with reload. Bridge intercepts the app container in the deployment's pods and tunnels its traffic to the local instance. Down tears it all down when you are done.

With VS Code attached through a remote attach launch config, a breakpoint on the items route catches the next real request. Inspecting the decoded JSON web token shows the key is email with a lowercase e; the code asked for an uppercase one. One character fixed, Uvicorn reloads, and the page still returns 500, because he forgot to save the file. A very honest demo. Saved, it works.

## Why it matters

"So there's no need anymore for a docker compose or vagrant setup or any custom scripts that create a developing infrastructure which is not really matching your production systems," Michael Schilonka said at Conf42 Cloud Native 2022. The pattern is language-agnostic; Python is just the example.

## Who should watch

Developers whose services sit behind sidecars, auth proxies or meshes and who debug with print statements and redeploys. It is a hands-on demo, and the repo is public if you want to follow along.

## Related Conf42 talks

- Shai Almog on [debugging containers with kubectl debug](https://www.conf42.com/Cloud_Native_2022_Shai_Almog_debugging_containers_kubectl_debug_koolkits), from the same event.
- Matan Cohen on [Skaffold and Helm for local Kubernetes development](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.
- Anita Ihuman on [Kubernetes development and testing](https://www.conf42.com/Cloud_Native_2025_Anita_Ihuman_kubernetes_development_testing) at Conf42 Cloud Native 2025.

[Watch Michael Schilonka's talk](https://www.conf42.com/Cloud_Native_2022_Michael_Schilonka_debugging_container_sidecar_kubernetes_gefyra)

[Watch the talk on YouTube](https://youtu.be/FazRUwBWPUI).

## Watch the talk

[Debugging a container with a sidecar in Kubernetes using Gefyra](https://www.conf42.com/Cloud_Native_2022_Michael_Schilonka_debugging_container_sidecar_kubernetes_gefyra) at Conf42 Cloud Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
