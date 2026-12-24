# Security writes the zero trust policy, platform teams make it real

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/zero-trust-kubernetes-platform-teams

In short: Steve Judd (Jetstack, a Venafi Company) at Conf42 Cloud Native 2023 on why platform engineers should implement zero trust in Kubernetes

Zero trust in Kubernetes stalls less on tooling than on ownership. At Conf42 Cloud Native 2023, Steve Judd, Chief Architect at Jetstack, a Venafi Company, argues that security teams know which policies a cluster needs but rarely have the Kubernetes depth to implement them, and that the people who do are the platform engineers. His answer to "shift left" is to shift sideways, to the platform team.

It is a short talk built on conversations Judd has as a consultant with security teams trying to bring zero trust into Kubernetes estates. Treat it as a framing talk, not a tutorial.

## What does zero trust actually mean?

Judd starts with Forrester's definition: a security model that denies access to applications and data by default, and grants access to networks and workloads only through policy informed by continuous, contextual, risk-based verification of users and their devices. His short version: never trust, always verify, every time.

Four principles sit under it:

- **Least privilege.** Give a requester exactly the access the request needs. His example: don't hand everyone cluster-admin, because for sure they don't need it.
- **Per-request authentication and authorisation.** Every call, not once per session.
- **Identity-based.** Machines need identities as much as people do: servers, VMs, IoT devices, pods. In practice that means X.509 certificates.
- **Context-based.** Where is the request coming from, and is that normal for this identity? A UK-based user suddenly calling from Russia should change the answer.

The goal of all four is to stop lateral movement: an attacker who lands on one server shouldn't be able to wander on to the next.

## Why is it hard in a cloud native estate?

Judd lists four challenges. Machine identities are multiplying fast (pods, jobs, services), and if each needs a certificate that is issued, renewed and revoked, doing it by hand is not an option. Access control raises questions of level, updates and enforcement. Shift-left security sounds right, but development teams have competing priorities. And someone has to own governance: who defines the policies and checks they are enforced?

## What does Kubernetes give you out of the box?

Three native features. RBAC, which can be very granular about what a workload may do. Network policies, which define which pod talks to which pod on which port, provided your CNI driver implements them, and not all do. And pod security, where the manifest declares the constraints containers must run under and the Pod Security Admission controller refuses pods that don't comply.

Then three add-ons. cert-manager, which Judd calls the de facto tool for X.509 certificates inside a cluster.  A service mesh such as Linkerd or Istio for mutual TLS between workloads and traffic policies that go beyond network policies. And policy-based admission controllers such as Kyverno and Gatekeeper for richer rules every deployment must meet.

## So who should hold the pen?

This is the talk's real point. "Security teams deeply understand what security policies need to be introduced, what they look like, but they aren't necessarily the right people for actually implementing those policies," Steve Judd said at Conf42 Cloud Native 2023.

Platform engineers already have three things the job needs: Kubernetes expertise, automation know-how, and familiarity with the tools that run, or should run, in the cluster, Istio, Linkerd and cert-manager among them. Security keeps the lead on defining policy; platform engineering implements and probably enforces it. The closing slide puts the onus on security teams to reach out first and collaborate.

It is a tidy answer to the governance question too: the team that owns the golden paths is also the team that can make the secure path the default one.

## Who should watch

Security leads planning a zero trust programme for Kubernetes and wondering why tickets to app teams go nowhere, and platform teams who want vocabulary for the conversation. If you want YAML, pair it with one of the hands-on talks below.

## Related Conf42 talks

- Ara Pulido on [policy-as-code with OPA and Gatekeeper](https://www.conf42.com/Cloud_Native_2021_Ara_Pulido_poilcyascode_kubernetes_opa_gatekeeper) at Conf42 Cloud Native 2021.
- Atif Siddiqui on [cloud network segmentation in pursuit of zero trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) at Conf42 Platform Engineering 2023.
- Md Azmal on [Istio ambient mesh for zero trust](https://www.conf42.com/Kube_Native_2023_Md_Azmal_ambient_mesh_sidecar_zero_trust) at Conf42 Kube Native 2023.

[Watch Steve Judd's talk](https://www.conf42.com/Cloud_Native_2023_Steve_Judd_zero_to_hero_platform_engineers)

[Watch the talk on YouTube](https://youtu.be/z_CuM68jIHM).

## Watch the talk

[From zero to hero: how platform engineers are Zero Trust rainmakers](https://www.conf42.com/Cloud_Native_2023_Steve_Judd_zero_to_hero_platform_engineers) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
