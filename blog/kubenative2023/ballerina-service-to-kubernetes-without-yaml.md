# From Ballerina service to running pod without writing a line of YAML

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/ballerina-service-to-kubernetes-without-yaml

In short: Anuruddha Liyanarachchi (WSO2) at Conf42 Kube Native 2023 on Ballerina, a language whose compiler writes your Dockerfile and Kubernetes manifests

Anuruddha Liyanarachchi, Technical Lead at WSO2, demoed at Conf42 Kube Native 2023 the party trick that makes Ballerina interesting to Kubernetes people: write an HTTP service, run bal build --cloud=k8s, and the compiler hands you a Docker image, a Deployment, a Service and a HorizontalPodAutoscaler, ready for kubectl. The broader pitch is a language built for integration, where network endpoints, JSON and concurrency are first-class rather than bolted on through a framework.

It is a WSO2 talk about WSO2's language, half overview and half live demo, with the demo the stronger half.

## What is the integration gap?

His framing: modern apps are mostly conversations with endpoints (databases, SaaS APIs, devices), and "integration is the discipline of resilient communication between endpoints," Anuruddha Liyanarachchi said at Conf42 Kube Native 2023. Doing it well means transactions, compensation, circuit breakers, discovery, protocol handling and mediation.

Historically you picked one of two sides. ESBs, EAI and BPM tools understand integration but aren't agile. General-purpose languages like Java and Node are agile but don't understand integration, so you add Apache Camel or Spring Integration and inherit their complexity and learning curve. WSO2 says it has worked on more than 1,000 integration projects and that nearly every one landed on one side of that gap. Ballerina, developed at WSO2 since 2016 and first released in February 2022, is its attempt to close it.

## What makes Ballerina different?

- **Network primitives in the language**: services, resources and clients are syntax, not annotations.
- **Structural, flexible typing**, used both for static checking and for describing service interfaces.
- **Type-safe, declarative handling of JSON, XML and tables**, plus language-integrated queries.
- **Code and sequence diagram are the same program.** The VS Code extension renders any function as a sequence diagram and lets you edit either side. His example pulls open pull requests from GitHub and writes them to Google Sheets.
- **Concurrency** through language-managed threads called strands, with safety checks.

The tooling list is long for integration work: OpenAPI, GraphQL and AsyncAPI client and service generators, a FHIR/HL7 tool, EDI tooling, a graphical data mapper, entity-relationship diagrams generated from records with SQL to match, remote debugging and an architecture view across multiple services.

## How many ways can you ship it?

bal build gives an executable JAR; bal build --graalvm a native image; --cloud=docker generates the Dockerfile and image, and combining the two gives a GraalVM container. --cloud=k8s adds Kubernetes manifests. There is built-in support for AWS Lambda and Azure Functions too. Programs emit OpenTelemetry-compatible observability data without extra code, and logs can be shipped to Elasticsearch.

## What does the demo build?

A geodata service on port 9090, on Ballerina Swan Lake Update 7. Pass it an IP address and it calls IP-API for latitude and longitude, passes those to a weather API, and returns a merged record: city, country, ISP, temperature, conditions. The API key is a Ballerina configurable read from the environment. curl locally says one IP is in the United Kingdom, where it is raining heavily, which is the most believable output of any demo at the conference.

Then Kubernetes, on Rancher Desktop. He adds a readiness resource through the graphical editor and watches the code appear, then a Cloud.toml with the image name and tag, a ConfigMap reference for the API key and a readiness probe. The first build fails, and the useful part is why: the compiler checked the probe path against the actual service resources and caught his typo. Fixed, the build produces the image and manifests: a ClusterIP Service on 9090, a Deployment with the ConfigMap injected and a 30-second readiness delay, and an HPA. kubectl create, wait out the probe, expose as a NodePort, and the same curl works against the cluster.

## Who should watch?

Integration developers stuck between an ESB and a pile of Spring config, and Kubernetes folks curious what a language with deployment knowledge baked into the compiler looks like. If you already write Ballerina, it is a summary of the toolchain.

## Related Conf42 talks

- Anupama Pathirage on [the Ballerina programming language](https://www.conf42.com/Cloud_Native_2023_Anupama_Pathirage_ballerina_programming_language) at Conf42 Cloud Native 2023.
- Anupama Pathirage on [Kubernetes deployments with Ballerina](https://www.conf42.com/Kube_Native_2024_Anupama_Pathirage_kubernetes_ballerina_deployments) at Conf42 Kube Native 2024.
- Robert Hoffmann on [replacing YAML with software using cdk8s](https://www.conf42.com/Kube_Native_2023_Robert_Hoffmann_yaml_software_cdk8s) at the same event.

[Watch Anuruddha Liyanarachchi's talk](https://www.conf42.com/Kube_Native_2023_Anuruddha_Liyanarachchi_network_services_realworld_ballerina)

[Watch the talk on YouTube](https://youtu.be/KCB4wynFdBY).

## Watch the talk

[Simplify Network Services for Real-World, Cloud Native Applications with Ballerina](https://www.conf42.com/Kube_Native_2023_Anuruddha_Liyanarachchi_network_services_realworld_ballerina) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
