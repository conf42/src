# cdk8s turns 45 lines of Kubernetes YAML into 13 lines that say what you meant

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/kubenative2023/cdk8s-45-lines-yaml-to-13-code

In short: Robert Hoffmann (AWS) at Conf42 Kube Native 2023 on cdk8s and cdk8s+, writing Kubernetes manifests as typed, reusable code instead of copy-pasted YAML

An HTTP echo server on Kubernetes takes about 45 lines of YAML: a Deployment, a Service and an Ingress, with the same label and port repeated everywhere and names that must match by hand. At Conf42 Kube Native 2023, Robert Hoffmann, Senior Solutions Architect at AWS, rewrites it with cdk8s, then with cdk8s+, and lands at about 13 lines of TypeScript that read like a sentence. His argument is less about saving keystrokes and more about writing infrastructure for humans.

He opens by confessing he hates YAML, and that there were times he "could swear that yaml, it really stands for yelling at my laptop." A crowd-pleaser, and a fair description of the problem.

## What is wrong with plain Kubernetes YAML?

His list is short and familiar. One logical change means edits in several places. That leads to copy-paste, or to a templating engine. Sharing needs a special package manager such as Helm. The total is high cognitive load spent on details nobody cares about, like making sure the Service selector matches the pod labels.

## How does cdk8s work?

cdk8s (Cloud Development Kit for Kubernetes) is an open-source framework and CNCF sandbox project. You write code in TypeScript, Python, Java or Go, run `cdk8s synth`, and get plain vanilla Kubernetes manifests with no trace of where they came from. It sits next to AWS CDK and CDKTF (which outputs Terraform), and shared constructs live on Construct Hub at constructs.dev.

The lifecycle he walks through:

- `npm install -g cdk8s-cli`, then `cdk8s init typescript-app` (or go, java, python) to scaffold a project.
- `cdk8s import` to generate classes for a given Kubernetes API version. The neat trick: feed it a CRD and you get classes for that too. His example is the Jenkins operator, so Jenkins instances become typed objects.
- Write a Chart class (one Chart becomes one manifest) and add constructs to it, then instantiate an App.
- `cdk8s synth`, then deploy however you already deploy: `kubectl apply` on the dist folder, or commit the output to Git and let your GitOps tooling pull it.

Because it is a real language, you get code completion, inline docs and types. You can pull the port and labels into one variable. You can skip naming the Service at all: cdk8s generates a unique name and you reference it from the Ingress. Package the result as your own construct and publish it to an internal or public artifact repository like any library.

## Where do the 13 lines come from?

From abstraction, which he calls the main benefit of programming that the first rewrite has not used yet. cdk8s has construct levels. L0 is the bare API object. L1 is the auto-generated Kubernetes kinds (`KubeDeployment` and friends) produced by import. L2 is handcrafted, high-level constructs, and that is cdk8s+.

With cdk8s+, the echo server is a `Deployment` with a container and a call to `exposeViaIngress`. Under the hood it still creates the Deployment, Service and Ingress and wires the labels, ports and references between them. You never see that wiring, and since it is the same every time, as he put it, "You can only mess it up." He ties it to Robert C. Martin's clean code: the code tells a story (create a deployment, expose it via ingress) that a reviewer can read, instead of a bag of objects linked only by matching strings. Teams can bake security defaults into their own constructs and hand them out as a platform.

## When should you not use it?

He is upfront about three cases. You like your existing tools: fine, but cdk8s can import existing YAML manifests, so mixing is allowed and a small new project is a good place to try it. You don't like coding: control flow can make infrastructure code complicated, though in his experience cdk8s code reads top to bottom. And you author Helm charts: cdk8s can deploy a chart with parameters but cannot create one, which at the time was the area of planned features he wanted Helm users' feedback on.

## Who should watch

Platform engineers drowning in Helm templates and Kustomize overlays, and developers who keep avoiding the Kubernetes side of their service because of the YAML. It is a clear, well-paced 101 with code on every step; if you already ship cdk8s, the construct-levels section is the part worth your time.

## Related Conf42 talks

- Robert Hoffmann's earlier take on [cdk8s at Conf42 JavaScript 2022](https://www.conf42.com/JavaScript_2022_Robert_Hoffman_stop_being_yaml_engineer_cdk8s).
- Abhishek Gupta on [removing YAML by writing Go code](https://www.conf42.com/Kube_Native_2022_Abhishek_Gupta_building_apps_removing_yaml_writing_go_code) at Conf42 Kube Native 2022.
- Ran Isenberg on [AWS CDK best practices](https://www.conf42.com/Cloud_Native_2023_Ran_Isenberg_aws_cdk_best_practices).

[Watch Robert Hoffmann's talk](https://www.conf42.com/Kube_Native_2023_Robert_Hoffmann_yaml_software_cdk8s)

[Watch the talk on YouTube](https://youtu.be/jzAOVoBPPBA).

## Watch the talk

[Go from Kubernetes YAML engineer to software engineer with CDK8s](https://www.conf42.com/Kube_Native_2023_Robert_Hoffmann_yaml_software_cdk8s) at Conf42 Kube Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
