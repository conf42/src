# Ballerina writes the Dockerfile and the Kubernetes YAML for you

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/kubenative2024/ballerina-generates-your-kubernetes-yaml

In short: Anupama Pathirage (WSO2) at Conf42 Kube Native 2024 on Ballerina generating Docker and Kubernetes artifacts straight from integration code

What if the compiler that already knows your service's ports and resource paths also wrote its Dockerfile and Kubernetes manifests, and refused to build when your readiness probe pointed at the wrong path? At Conf42 Kube Native 2024, Anupama Pathirage, Director of Engineering at WSO2, where she leads Ballerina development and developer relations, shows how the open source Ballerina language takes an integration service from code to a running Kubernetes deployment without anyone hand-writing YAML.

It is a tour of a language her team builds, so expect a product tour: the first half covers Ballerina's development tooling, the second half is a live demo from VS Code to Rancher Desktop.

## Why should the application developer care about deployment?

Pathirage's opening argument is that development and deployment are no longer separate jobs. Cloud integration means many services and APIs working together, highly dynamic environments with containers and autoscaling, configuration overhead for scaling and monitoring, and security and compliance across all of it. If the developer has to think about all that anyway, the language may as well help.

## What makes Ballerina different from another general-purpose language?

Ballerina, developed by WSO2 since 2016 and first released in February 2022, is optimised for integration. Its syntax sits in the C, Java and Go family, but its abstractions target three things integrations always fight with: data (shape, manipulation, communication), network (clients and services over different protocols) and concurrency. "The compiler itself can detect some data races during the compile time," Anupama Pathirage said at Conf42 Kube Native 2024, which matters because integration applications are inherently concurrent.

The tooling list is long. Every program gets an automatic, editable sequence diagram in the VS Code plugin, so a service that reads from GitHub and writes to Google Sheets shows both endpoints at a glance. There are graphical designers for REST and GraphQL services, a visual data mapper over Ballerina's record type (the canonical representation for JSON, XML and the rest), documentation generated from code comments, a persist module that works like an ORM over databases, Redis, Google Sheets or in-memory stores, and more than 600 connectors, with an OpenAPI tool to generate new ones from a spec. AI features include GitHub Copilot awareness of the syntax, an assistant that generates unit tests and documentation, and an automap feature for the data mapper.

## From `bal build` to a running pod

The deployment story is the point of the talk. `bal build` produces a self-contained JAR. Add `--cloud=docker` and you get a Dockerfile and image with the required dependencies; add `--cloud=k8s` and you get Kubernetes artifacts too. A `Cloud.toml` file adjusts what is generated at build time, and because the compiler understands resources, configurable variables and service definitions in the code, the output matches the application.

Observability comes along without extra code: every Ballerina program is observable by OpenTelemetry tools, with metrics in Prometheus and Grafana, tracing in Jaeger or Zipkin, and logging through the Elastic Stack.

## The demo: a hotel booking service

The demo is a hotel reservation backend that takes booking requests from a web portal, checks room availability with a room service, transforms the data (first and last name merged in the data mapper) and returns confirmed reservations. `bal run` starts it locally on port 9090, and curl and the built-in Try It view hit the rooms and bookings resources.

Then the useful bit. Pathirage adds a readiness resource, declares a readiness probe in `Cloud.toml` with the base path `/hotel`, and runs the Kubernetes build. It fails: the probe path in the config does not match the resource function name, and the compiler catches it. One fix later, the target directory holds a Dockerfile and a Kubernetes YAML with the service, replicas, image name and the readiness probe with a 30-second initial delay. Applied to Rancher Desktop, the service comes up behind a NodePort, and the same requests now succeed through the cluster. No YAML typed by hand.

## Who should watch

Integration developers tired of maintaining manifests next to their code, platform teams weighing how much deployment knowledge to push onto application developers, and anyone curious about a language that treats services and network clients as first-class syntax. If your stack is settled on Java or Go with Helm charts, watch for the idea of compiler-checked deployment config rather than the language itself.

## Related Conf42 talks

- Anupama Pathirage on [the Ballerina programming language](https://www.conf42.com/Cloud_Native_2023_Anupama_Pathirage_ballerina_programming_language) at Conf42 Cloud Native 2023.
- Anuruddha Liyanarachchi on [real-world network services with Ballerina](https://www.conf42.com/Kube_Native_2023_Anuruddha_Liyanarachchi_network_services_realworld_ballerina) at Conf42 Kube Native 2023.
- Matan Cohen on [Skaffold and Helm for local Kubernetes development](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.

[Watch Anupama Pathirage's talk](https://www.conf42.com/Kube_Native_2024_Anupama_Pathirage_kubernetes_ballerina_deployments)

[Watch the talk on YouTube](https://youtu.be/AAef0XFLQHE).

## Watch the talk

[From Code to Cloud: Mastering Kubernetes Deployments with Ballerina](https://www.conf42.com/Kube_Native_2024_Anupama_Pathirage_kubernetes_ballerina_deployments) at Conf42 Kube Native 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
