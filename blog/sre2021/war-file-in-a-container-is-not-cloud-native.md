# A WAR file in a container is a first step, not a migration

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/war-file-in-a-container-is-not-cloud-native

In short: JJ Asghar (IBM) at Conf42 Site Reliability Engineering 2021 on the gotchas enterprises hit moving a monolith to Kubernetes, from doubled schedulers to the CCB

One enterprise JJ Asghar worked with had a three-node Kubernetes cluster where only one node ever did any work. At Conf42 Site Reliability Engineering 2021, the IBM Cloud developer advocate explains why: they had wrapped a Java monolith, scheduler and all, in a container, so every job spawned another process inside the same pod. His talk is a tour of the gotchas companies hit when they assume bare metal to VMs is the same as VMs to containers.

The stories come from several real companies, merged into one fictional conglomerate, AsgharLabs, to keep the guilty anonymous.

## What questions should you ask after containerizing?

JJ usually arrives after a few migrations that were declared successful and asks deceptively simple questions:

- **Who containerized your app?** Developers, operations, or a centre of excellence that lacked the skills of either? With strong separation of powers, you need to know who built the container and why they made the choices they made.
- **Why did you containerize it?** Often because an executive read that the stack had to be next gen. His view: if you are making money and do not need to, you should not.
- **Where did you deploy it?** Some clouds give you all you can eat in year one and then the bill jumps. Did anyone compare providers, or was the choice forced on you?
- **What did you actually containerize?** In one conversation the answer was an EAR or WAR file shoved into a container and pushed to Kubernetes, followed by confusion about why nothing improved.

## Replatform, repackage, refactor

His architecture path, with WebSphere as the canonical example (he works at IBM, after all): replatforming the legacy app into a container on OpenShift or Kubernetes is a fine first step but gains you almost nothing. Repackaging the EAR into a few WARs lets parts talk and scale independently, and the return on investment starts. Real benefit comes from refactoring with the strangler pattern, peeling features off into microservices and letting Kubernetes do the scheduling, so releases stop being big-bang events every few months.

That also means auditing what you are doubling up on. The idle nodes came from an in-app Java scheduler competing with the Kubernetes scheduler. The same goes for the F5 in front of a cluster that already has ingress. The punchline: that company still had not broken out the scheduler, because it was harder than they thought and other priorities won.

## Why is everything so complicated now?

> "your app has already probably always been this complicated. You just now get to see into the complication"

JJ Asghar said that at Conf42 Site Reliability Engineering 2021. Microservices spread knowledge that used to sit with two or three enterprise architects, which kills tribal knowledge and exposes bottlenecks. The cost is captured in a slide quote from Robb Kidd: you had one ornery bull mastiff, now you have 13 yipping chihuahuas to feed. And a line JJ borrowed from elsewhere:

> "We replaced our monolith with microservices, so every outage is like a murder mystery."

The answer is standardised logging and standardised APIs between teams, so people can reconstruct what happened.

## What has to change in the culture?

The change control board has to go. JJ remembers being the operations person woken at 3am on a Saturday to ship code a room of managers had thumbs-upped; that does not survive releasing ten to fifteen times a day. Replace it with CI/CD pipelines, agreed formatting and linting (he credits `go fmt` for how readable Go is at 3am), and real collaboration rather than status meetings and Jira tickets. One subsidiary rotated one engineer between tribes every sprint; onboarding became negligible and velocity jumped.

Monitoring changes too: Nagios will not cut it, and a single pane of glass is mostly for marketing. Expect several tools and people who know them. Money changes as well: you cannot depreciate cloud spend, so build a bridge to your CFO and accounting team. And if you run plain upstream Kubernetes, support may in practice be Stack Overflow; managed services or OpenShift give you someone to call.

## Who should watch

Architects and SRE leads at enterprises with a containerised monolith that did not deliver the promised savings. It is a stories-and-questions talk, light on code, heavy on the conversations you should have before the next sprint. His closing advice: ask whether you need to at all, and if you do, look for optimisations instead of features for a while.

Related Conf42 talks: [Hareesh Iyer on modernising monoliths into microservices](https://www.conf42.com/Cloud_Native_2024_Hareesh_Iyer_modernize_monoliths_microservices), [Lerna Ekmekcioglu on moving from monolith to microservices on AWS](https://www.conf42.com/Cloud_Native_2022_Lerna_Ekmekcioglu_monolith_microservices_aws), and JJ's later talk on [using GitOps to wrangle clusters](https://www.conf42.com/Cloud_Native_2022_JJ_Asghar_leveraging_gitops_wrangle_clusters_projects).

[Watch JJ Asghar's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_JJ_Asghar_migrating_monolith_cloudnative_stumbling_blocks)

[Watch the talk on YouTube](https://youtu.be/619imFuw7gw).

## Watch the talk

[Migrating a monolith to Cloud-Native and the stumbling blocks that you don’t know about](https://www.conf42.com/Site_Reliability_Engineering_2021_JJ_Asghar_migrating_monolith_cloudnative_stumbling_blocks) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
