# Thirty clusters per workshop is how you end up building a cloud

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/accidental-cloud-on-ibm-cloud

In short: Mofizur Rahman (IBM) at Conf42 Golang 2021 on how workshop cluster automation grew from Bash into a Go cloud interface on top of IBM Cloud

Nobody sets out to build a cloud on top of their own cloud. At Conf42 Golang 2021, Mofizur Rahman, Developer Advocate at IBM, told [how his team did it anyway](https://www.conf42.com/Golang_2021_Mofizur_Rahman_cloud_cloud_native): a two-person side job of creating Kubernetes clusters for workshops turned into a Go backend and a React UI that mimics IBM Cloud, with bulk creation, round-robin placement across data centres and Ansible post-provisioning. Then, refreshingly, he spends the second half arguing you probably shouldn't do the same.

His working definition: a cloud is someone else's computer, on demand, with some way for users to reach it.

## What problem forced it?

The numbers, from his slides: an average of 10 to 20 workshops a month, two to four a week, each needing about 30 Kubernetes or OpenShift clusters (the most they had done was around 150). Subnets, volumes per data centre and clusters per account all have limits, and there were no workshop metrics. The team owning all this was two people, for whom it wasn't the main job.

## Why weren't the obvious fixes enough?

He walks through three generations.

**The worst solution:** click each cluster into existence in the console and grant every attendee access by hand. He estimates four hours per workshop for the workshop lead and account owner, two full working days in a four-workshop week. Clusters created on Friday for a Monday workshop burn money all weekend, and anything needing Istio or Knative on top was out.

**The passable solution:** the CLI in a Bash script, a config file per workshop request (reused to delete the resources afterwards), a GitHub repo to track requests, and a small web app where attendees enter their email and get added to the account with the right permissions. Since it's a for loop, five clusters or 500 cost the same effort. Mofizur Rahman said at Conf42 Golang 2021: "So not always like a full blown software solution is the best answer, but this is good enough for most cases."

The catch: someone's laptop has to run it, Bash error handling is thin, and it's still manual.

**The current solution:** a React UI that looks like IBM Cloud, a Go API that wraps the IBM Cloud APIs, and AWX, the open source upstream of Ansible Tower, running jobs and post-provisioning playbooks. Things the real console didn't offer: delete many resources at once, ask for N clusters, spread them round-robin across, say, all North American data centres to dodge subnet and volume limits, and tick post-provisioning tasks such as Knative, OpenShift versions, Cloud Paks or the Cloud Native Toolkit. Anyone can now be taught to spin up resources in about five minutes, and because it's their own code they can add retries and rate limits.

## What does the Go side look like?

A monorepo. The main app is a REST API built with Echo, serving the React front end on port 9000. Authentication is borrowed from IBM Cloud itself (log in with your IBM ID), which neatly removes the hardest part of building a cloud, user management. Most endpoints are thin wrappers over the IBM Cloud Kubernetes Service API, built by reading its Swagger docs, and a second package does the same for AWX: list workflow job templates and launch them. New post-provisioning steps are just new Ansible playbooks. The project is open source.

## What was still missing?

Scheduling, metrics and self-service. The UI still needs a human, so weekends and time zones still cost money; he reckons creating clusters three hours before a workshop would roughly halve its cost. The roadmap: GitHub workshop requests turned into cluster requests by a cloud function, with manual approval; scheduled creation and deletion; opening it to other teams; and completion metrics to right-size requests (asked for 50 clusters, used 30, get 35 next time). The single app was being split into provisioner, scheduler, reclaimer and notifier services.

## Should you build your own cloud interface?

His checklist: your cloud has no easy way to do what you need, you keep writing custom code against it, other teams do the same, and you struggle to keep resources in check. Even then, infrastructure as code comes first (Terraform, Pulumi, Ansible, Chef, Puppet, plus CI/CD from GitHub Actions to Tekton), and a custom solution belongs at the bottom of the list. Mofizur Rahman said at Conf42 Golang 2021: "So all code is technical debt."

The reasons to do it anyway are real: six teams maintaining six scripts is a bigger dependency than one tool, most teams shouldn't need to understand raw cloud resources, and a wrapper can answer questions the console can't, such as who last used a resource and whether its size was approved. His considerations: do only what is necessary, expect cloud APIs to change under you, solve your problem and your neighbours', not the general cloud problem, and don't start by building the cloud.

## Who should watch

Developer relations and platform teams who provision environments for other people, and anyone whose Bash script has quietly become critical infrastructure.

## Related Conf42 talks

- Matan Cohen on [Skaffold, Helm and local Kubernetes development](https://www.conf42.com/Golang_2021_Matan_Cohen_skaffold_helm_kubernetes_local_development) at Conf42 Golang 2021.
- Oliver Fuerst on [DevOps automation](https://www.conf42.com/Golang_2021_Oliver_Fuerst_devops_automation) at Conf42 Golang 2021.
- Huseyin Babal on [a Swiss army knife for SaaS products](https://www.conf42.com/Golang_2023_Huseyin_Babal_swiss_army_knife_saas_products) at Conf42 Golang 2023.

[Watch Mofizur Rahman's talk](https://www.conf42.com/Golang_2021_Mofizur_Rahman_cloud_cloud_native)

[Watch the talk on YouTube](https://youtu.be/vlggcXV2lcc).

## Watch the talk

[How we accidentally created a Cloud on our Cloud](https://www.conf42.com/Golang_2021_Mofizur_Rahman_cloud_cloud_native) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
