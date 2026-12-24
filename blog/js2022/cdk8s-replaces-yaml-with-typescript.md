# 45 lines of Kubernetes YAML become 13 lines of TypeScript with cdk8s

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/js2022/cdk8s-replaces-yaml-with-typescript

In short: Robert Hoffman (AWS) at Conf42 JavaScript 2022 on writing Kubernetes manifests as real code with cdk8s and cdk8s+ instead of hand-copied YAML

A trivial echo server on Kubernetes (one Deployment, one Service, one Ingress) takes about 45 lines of YAML, and most of them are the same label, port and name typed three times. At Conf42 JavaScript 2022, Robert Hoffman, Senior Solutions Architect at Amazon Web Services, rebuilds that echo server with cdk8s, the Cloud Development Kit for Kubernetes, and then with cdk8s+, where it shrinks to about 13 lines of TypeScript that read like the sentence you'd say out loud.

"I know some engineers who swear that Yaml stands for yelling at my laptop," Robert Hoffman said at Conf42 JavaScript 2022.

## What's actually wrong with YAML?

His teardown of the echo server is the most useful five minutes for anyone who has debugged a Service that selects zero pods. The `app: echo` label has to match between the Deployment and the Service. The container port appears in the Deployment, again in the Service, and again in the Ingress. The Service name has to be typed identically in the Ingress. None of it is DRY, all of it is copy-paste, and a typo in any copy fails quietly.

He sums it up as: YAML is static (no real conditionals or variables), it promotes copy-paste, it is hard to customise and share because there's no native inputs and no YAML package manager, and Kubernetes itself adds a high cognitive load with all its dials and knobs.

## How does cdk8s work?

cdk8s is an open source framework (a CNCF sandbox project) where you model Kubernetes resources as classes in TypeScript, JavaScript, Python, Java or Go. The workflow:

1. Install the CLI with `npm install -g cdk8s-cli` (Homebrew works too).
2. `cdk8s init typescript-app` scaffolds a project; Go, Java and Python templates exist.
3. `cdk8s import` generates classes for the Kubernetes API version you target. Hand it a CRD file, his example is Jenkins, and you get typed classes for your operators' custom resources too.
4. Write the code, then `cdk8s synth` writes plain manifests to the `dist` folder.
5. Deploy them with `kubectl apply` or your GitOps pipeline.

The important design choice is step 4: the output is vanilla YAML with no runtime dependency on cdk8s, so linters, policy checks and GitOps controllers don't know or care how it was produced. You can also mix it with existing YAML in the same deploy.

Even the generated level-1 classes such as `KubeDeployment` help. Your IDE now offers autocompletion and inline docs for every property, the port becomes one variable, the labels are defined once, and the Service exposes a generated, collision-free name for the Ingress to reference. No more naming things by hand, the famous hard problem.

## Where cdk8s+ earns its keep

Constructs come in levels. L0 is the bare API object, L1 the auto-generated one-to-one classes, and L2 the handcrafted high-level APIs of cdk8s+. With the L2 Deployment you give it the image, the args and the port, then call the expose-via-ingress helper with a path and a prefix match. The Service, the Ingress, every label and every name reference are generated for you. That's the drop from 45 to 13 lines: roughly a factor of three less to write.

He ties it to Robert C. Martin's Clean Code: the code should tell a story a teammate (or you, a year later) understands at a glance. Here the story is literally create a deployment, expose it via ingress.

Because they're packages in your language's registry, constructs can be shared like any library. Constructs Hub (constructs.dev) collects community-published ones.

## When should you not use it?

He gives three honest reasons. You're happy with your current tools (though you can mix and match). You don't like coding, which is fair, because code means abstraction.

"Abstractions are nice when they work and you really hate them when they do not work," he said at Conf42 JavaScript 2022.

And you author Helm charts: cdk8s can deploy and use Helm charts as an end user, but it can't author their internals.

## Who should watch

TypeScript developers who got handed a Kubernetes cluster, and platform teams tired of reviewing copy-pasted manifests. It's an introduction with one worked example rather than a production migration story, and it comes from an AWS architect, though cdk8s itself works on any cluster, not just in the cloud.

## Related Conf42 talks

- Abhishek Gupta on [removing YAML by writing Go code](https://www.conf42.com/Kube_Native_2022_Abhishek_Gupta_building_apps_removing_yaml_writing_go_code) at Conf42 Kube Native 2022.
- Denis Artyuhovich on [infrastructure as code on AWS with TypeScript](https://www.conf42.com/JavaScript_2021_Denis_Artyuhovich_IAC_AWS_TypeScript) at Conf42 JavaScript 2021.
- Roy Tal on [what the CDK means for infrastructure as code](https://www.conf42.com/Cloud_Native_2022_Roy_Tal_cdk_iac) at Conf42 Cloud Native 2022.

[Watch Robert Hoffman's talk](https://www.conf42.com/JavaScript_2022_Robert_Hoffman_stop_being_yaml_engineer_cdk8s)

[Watch the talk on YouTube](https://youtu.be/kQEYUtpDWjQ).

## Watch the talk

[Stop being a YAML engineer, be a software engineer with CDK8s](https://www.conf42.com/JavaScript_2022_Robert_Hoffman_stop_being_yaml_engineer_cdk8s) at Conf42 JavaScript 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
