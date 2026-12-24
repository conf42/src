# Skaffold makes your laptop's Kubernetes feel like production

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/skaffold-helm-bazel-local-kubernetes

In short: Matan Cohen (Wix) at Conf42 Golang 2021 on Go development on local Kubernetes with Skaffold, Helm for dependencies and Bazel for smart rebuilds

Your local setup can be fast or it can be like production, and most teams pick one. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development), Matan Cohen, Software Development Team Lead on the production platform at Wix, shows how his team gets both: Go services running on a local Kubernetes cluster with Skaffold, external dependencies pulled in with Helm, and Bazel deciding exactly which services a change needs to rebuild. Three live demos, all on Docker for Mac.

## What should a local dev setup optimise for?

His team owns developer experience for Wix's production engineers, so he starts with requirements. "you must have velocity, good experience and a fast feedback loop," Matan Cohen said at Conf42 Golang 2021.

He then places the usual options on a scale from nothing like production to exactly like production: running your code through tests, running a single service as a binary or container, a dockerised environment with the service plus its database and queues, and finally all services with full integration. The goal was to keep the feedback loop of the first option while getting as close as possible to the last.

## Skaffold watches, rebuilds, redeploys and cleans up

Skaffold, Google's tool for Kubernetes development, watches your files and continuously redeploys every change to a cluster, local or remote, then cleans up when you stop. He calls the idea continuous development. Setup is Docker for Mac with Kubernetes enabled, Skaffold from brew, and the Cloud Code extension for VS Code or IntelliJ.

The first demo uses Cloud Code's Go guestbook template: a backend, a frontend and MongoDB. The skaffold.yaml has two parts, build pointing at the artifacts and deploy pointing at the Kubernetes manifests. One skaffold dev builds both images, deploys all three pods, and serves the app on localhost, with Lens showing the pods. Then the loop:

- Rename the app in the frontend, and Skaffold rebuilds only the frontend.
- Add a ping handler to the Go backend, and only the backend is redeployed.
- Change a port in a Kubernetes manifest, and it redeploys almost instantly since no image needs rebuilding.

The part that sells it is debugging. Running on Kubernetes in debug mode from the IDE, he sets breakpoints in both the frontend and the backend handler, posts a guestbook entry, and steps from one service into the other inside the cluster. Cross-microservice debugging, on a laptop.

## How do you bring Postgres, Kafka and Redis along?

Skaffold is pluggable at every stage: build with the local Docker daemon, Google Cloud Build, Kaniko or Bazel; tag with Git commit IDs, SHA256 hashes or a Go template with env variables; deploy with kubectl, Helm or Kustomize. For dependencies he picks Helm, the Kubernetes package manager, with charts found on Artifact Hub (formerly Helm Hub).

A second file, skaffold-services.yaml, lists Helm releases with no build artifacts. skaffold run -f deploys it once without watching, unlike skaffold dev. He adds PostgreSQL, then Kafka and Redis, and one more run brings up Kafka with ZooKeeper and a Redis master and replica. The chart parameters still need tuning, he notes, but the shape is right. skaffold delete removes it all.

## Bazel knows which services a package change touches

Skaffold can tell which service changed, but not which services depend on a shared package you just edited. That is where Bazel, Google's language-agnostic build tool, comes in. Each directory has a BUILD file declaring its targets, which are generated rather than written by hand, and Bazel caches every layer of the dependency tree. At Wix, he says, backend groups mostly writing Scala cut their CI build times from hours to minutes after moving to Bazel.

The third demo has two services and two packages. Service one uses a sum package; service two uses sum and a multiply package. Edit sum and both services rebuild. Edit multiply and only service two does. Edit service one and nothing else moves.

## Who should watch

Go developers on Kubernetes teams whose local setup is docker-compose plus hope, and platform teams designing developer experience. The demos are mostly YAML and terminal, with very little Go code on screen.

## Related Conf42 talks

- Eugene Khabarov on [using just enough Bazel](https://www.conf42.com/Golang_2024_Eugene_Khabarov_build_enough_bazel) at Conf42 Golang 2024.
- Haseeb Majid on [reproducible development with Nix](https://www.conf42.com/Golang_2024_Haseeb_Majid_using_nix_reproducible) at Conf42 Golang 2024.
- Mahendra Bagul on [a secured gRPC server behind the NGINX ingress controller on KinD](https://www.conf42.com/Golang_2021_Mahendra_Bagul_KinD_nGinx_Ingress_Controller_Secured_gRPC_server), from the same event.

[Watch the talk on YouTube](https://youtu.be/PAiK53ucusk).

## Watch the talk

[Go development on local k8s with Skaffold](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
