# Write Kubernetes apps in Go and let cdk8s worry about the YAML

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/cdk8s-go-code-instead-of-yaml

In short: Abhishek Gupta (AWS) at Conf42 Kube Native 2022 on cdk8s, defining Kubernetes apps, reusable constructs and CRDs in Go code instead of YAML

Helm and Kustomize take some of the pain out of Kubernetes manifests, but what you write is still YAML. At Conf42 Kube Native 2022, Abhishek Gupta, Principal Developer Advocate at AWS, shows the alternative: define the application in Go with cdk8s, the CNCF's Cloud Development Kit for Kubernetes, and have it generate the YAML for you. His pitch is less removing YAML than pushing it behind the scenes, so it is no longer in your face all the time.

Abhishek Gupta said at Conf42 Kube Native 2022: "I'm a developer, I like to write code and the last time I checked, YAML isn't really a programming language."

The talk is about 20 minutes and almost all live coding, from an empty directory to a Kafka cluster on a local kind cluster.

## How does cdk8s work?

The workflow fits in a sentence: bootstrap a project, write code that describes your Kubernetes resources, run synth to turn it into YAML manifests, and deploy those however you like, with kubectl or a GitOps pipeline. cdk8s runs locally and the YAML it produces works on any cluster.

The code is a tree of constructs. Basic constructs (a Deployment, a Service, an Ingress, a persistent volume) go into a chart, which is itself a construct, and one or more charts go into an app, the root of the tree. Go is a first-class language; cdk8s also supports Python, TypeScript and Java.

## The low-level API is honest, cdk8s+ is pleasant

Gupta starts with cdk8s init for a Go app and writes the obligatory Nginx deployment against the low-level API. It works, and anyone who has written a manifest will recognise every field: labels, selectors, containers, images. It is also, as he warns, going to get pretty verbose once you build serious things from those primitives.

So he switches to cdk8s+, the higher-level API. A Deployment gets a container added and is exposed through a Service, and the boilerplate (selectors, matching labels) disappears. cdk8s synth writes the manifests into a dist folder, and the generated Deployment and LoadBalancer Service look exactly like what you would have written by hand. Port forward, and Nginx answers.

## Constructs are where the reuse happens

The WordPress demo is the most convincing part. First as two charts, one for MySQL and one for WordPress, with secrets, deployments, persistent volumes and claims, and services. Then folded into a single custom construct: a function that returns a construct (not a chart) and stands up the whole stack. Another team calls it like any built-in construct and gets a working WordPress with a database behind it. Gupta's point: you do not want multiple teams in your organisation writing that stack over and over. He ends the demo by publishing a post live from the WordPress admin console.

## CRDs become typed APIs

The advanced demo imports custom resource definitions. Using Strimzi, the operator for running Apache Kafka on Kubernetes, he runs cdk8s import against the Kafka and KafkaTopic CRD YAML straight from GitHub. That generates Go packages, and a Kafka cluster with ZooKeeper, its version, broker replicas and server config becomes ordinary Go code. Synth, apply, wait for the operator, then a console producer and consumer pass a hello-world message across the new cluster.

He closes on a reframing: infrastructure is code, as opposed to infrastructure as code. The difference is a real programming language with functions, types and packages instead of templated text.

## Who should watch

Go developers who write Kubernetes manifests and resent it, and platform teams thinking about how to hand application teams a reusable building block instead of a folder of templates. It is a hands-on introduction: GitOps integration, testing and packaging constructs get only a mention.

## Related Conf42 talks

- Robert Hoffman on [cdk8s from TypeScript](https://www.conf42.com/JavaScript_2022_Robert_Hoffman_stop_being_yaml_engineer_cdk8s) at Conf42 JavaScript 2022.
- Robert Hoffmann on [treating YAML as software with cdk8s](https://www.conf42.com/Kube_Native_2023_Robert_Hoffmann_yaml_software_cdk8s) at Conf42 Kube Native 2023.
- Jim Sheldon on [Terraform and GitOps for Kubernetes](https://www.conf42.com/Cloud_Native_2022_Jim_Sheldon_terraform_gitops_kubernetes_manage_infrastructure_aac), where the generated manifests could go next.

[Watch Abhishek Gupta's talk](https://www.conf42.com/Kube_Native_2022_Abhishek_Gupta_building_apps_removing_yaml_writing_go_code)

[Watch the talk on YouTube](https://youtu.be/Ytvb-vili9I).

## Watch the talk

[Building Kubernetes apps? How about removing YAML and writing Go code instead!](https://www.conf42.com/Kube_Native_2022_Abhishek_Gupta_building_apps_removing_yaml_writing_go_code) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
