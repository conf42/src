# Validate Kubernetes manifests in the editor, not in the cluster

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/validate-k8s-manifests-before-deploy

In short: Ole Lensmar (Kubeshop) at Conf42 Kube Native 2022 on the Kubernetes manifest lifecycle, four kinds of validation, and Helm plus Kustomize

A misspelled ConfigMap name can cost an afternoon, because Kubernetes' error messages will not tell you that is the problem. At Conf42 Kube Native 2022, Ole Lensmar, CTO of Kubeshop, walks through the life of a Kubernetes manifest, from kubectl-generated YAML to the object running in etcd, and makes one argument throughout: validate early, in your editor, against the YAML that will actually be applied, not the templates that produce it.

It is a manifest 101 that does not stay at 101 for long, with a short demo in Monokle, Kubeshop's open-source Kubernetes IDE.

## What is in a manifest?

The basics, done carefully. Every manifest has a kind and an apiVersion, metadata with a required name and an optional namespace (the pair must be unique: one pet store Service per namespace), optional labels and annotations, and the spec (or data) carrying the actual properties. The apiVersion and kind select the schema, which is JSON Schema as used by OpenAPI 3.0, with some limitations.

His warning on versions is the practical bit: the apiVersion is not the Kubernetes version. Kubernetes 1.24 accepts both v1 and v1beta1 of CronJob, and v1beta1 is gone in 1.25, so a cluster upgrade can break manifests that never changed. Use the latest stable apiVersion and check what your cloud provider's Kubernetes supports.

Objects reference each other in three common ways: by name (a ConfigMap ref), by object reference (name plus kind and API group, as in a roleRef) and by label selectors, which make one-to-many links. And once deployed, Kubernetes adds a status property and more metadata, so the object in the cluster never quite matches the file on disk.

## Four layers of validation

Lensmar splits validation into four:

1. **Syntax**: is it valid YAML or JSON?
2. **Schema**: are the properties and their values right for this kind and version?
3. **Links**: do the references point at objects that exist? Tricky, because the target may live in the cluster or another namespace, not in your files, and some references are optional so you only get a warning.
4. **Policy**: performance, resource allocation, security, networking, and team rules such as naming and labelling, typically written for Open Policy Agent in Rego.

OPA policies can run in a cluster gate, which helps, but by then you have to go back, fix and redeploy. In the demo he generates an Nginx Deployment with kubectl create deployment and a client-side dry run, and the schema check immediately flags null values kubectl wrote. Enabling an OPA rule flags that the process can elevate its own privileges; setting allowPrivilegeEscalation to false in the security context clears it, and the next rule (default capabilities not dropped) lights up straight after. Deployed to minikube, the live object shows everything Kubernetes added.

## Helm, Kustomize, or both

For dev, staging and production from one set of manifests, he lays out four approaches: YAML-native (Kustomize, yq), custom templating (Helm, Jsonnet), generating from code (cdk8s, Dekorate) and abstraction layers (Acorn). All of them end as YAML or JSON. Kustomize applies overlays to base manifests and is built into kubectl; his demo previews the same Deployment as one replica in dev, three in staging and five in prod. Helm packages an application as a chart with Go templates, parameterised by a values file and shared through repositories; even Minecraft has a chart.

The pattern he likes is both: Helm to package the app, Kustomize to overlay runtime settings the chart's authors never anticipated. He concedes it sounds complicated and is complicated. Either way, add a preview step to the lifecycle and validate the rendered output.

## Validate before you deploy

His tooling map is candid: kubectl creates and applies but does not help with editing or validation; IDE plugins can cover most of the lifecycle if you cobble them together and keep them compatible; validators like Trivy and Kubescape validate; Lens and k9s inspect clusters but are not built for authoring. On CI and in-cluster checks he does not mince words: from his point of view they come a little too late. You shouldn't be deploying things that have errors. Treat manifests like source code linting, in the IDE first, automated as a safety net.

And GitOps comes last, once the team is ready for it.

Ole Lensmar said at Conf42 Kube Native 2022: "Gitops is similar to maybe like adopting agile. It's not something that just one person does."

## Who should watch

Developers new to writing manifests, and DevOps teams who keep debugging deploy-time errors that a linter could have caught. Experienced Helm users will know the first half; the validation layers and the Helm-plus-Kustomize pattern are the parts worth the time.

## Related Conf42 talks

- Noaa Barki on [OPA, Conftest and Gatekeeper policy in action](https://www.conf42.com/Cloud_Native_2022_Noaa_Barki_open_policy_agent_conftest_gatekeeper_kubernetes_policy_in_action).
- Ara Pulido on [policy as code with OPA Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper).
- Abhishek Gupta on [writing Go with cdk8s instead of YAML](https://www.conf42.com/Kube_Native_2022_Abhishek_Gupta_building_apps_removing_yaml_writing_go_code), the generate-from-code option, at the same event.

[Watch Ole Lensmar's talk](https://www.conf42.com/Kube_Native_2022_Ole_Lensmar_edit_debug__secure_k8s_anifests)

[Watch the talk on YouTube](https://youtu.be/JTpuYKuEgjE).

## Watch the talk

[Edit, Debug, and Secure K8s Manifests: Why is it important and how can you get it right?](https://www.conf42.com/Kube_Native_2022_Ole_Lensmar_edit_debug__secure_k8s_anifests) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
