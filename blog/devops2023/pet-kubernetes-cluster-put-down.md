# Your Kubernetes cluster is the new pet, and it should go

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/pet-kubernetes-cluster-put-down

In short: Chris Nesbitt-Smith (UK Government) at Conf42 DevOps 2023 on why hand-built Kubernetes clusters became pets, and why vanilla managed services win

Kubernetes was supposed to turn our servers into cattle, and it did. The trouble, Chris Nesbitt-Smith argues at Conf42 DevOps 2023, is that the cluster itself became the pet. The consultant, working with UK Government among others and running Kubernetes in production since version 0.4, gives a short, very funny and slightly self-loathing talk with a blunt answer to its own title question: "Is it time to put your Kubernetes cluster down? Yes, it is."

## Where did the pet come from?

He starts with the history of pets versus cattle, usually traced to Bill Baker of Microsoft around 2006. Pets are Bob the mail server: when Bob goes down, the CEO cannot get his email and the sysadmins perform resuscitation rituals into the night. Cattle are web01 to web100, taken out the back and replaced. Kubernetes handles this beautifully for nodes and workloads, which get arbitrary names and are rescheduled when they fail.

So where is the pet? Look at what you do first with a brand-new cluster. It is not deploying anything the business cares about. It is installing the add-ons needed before it can run workloads at all, and the trend towards features living out of tree (flex volumes, policy, most of the SIG projects) makes that list longer. Then you need dev, integration, staging and QA clusters, plus separation between teams. Then an upgrade lands that patches a vulnerability you care about, and you are testing every app against every permutation.

That is day-two operations, and it is where versions drift and teams pick different ingress controllers (Kong here, NGINX there, Apache and Envoy elsewhere), each for good reasons. "Congratulations, you're now the proud owner of a pet shop," Nesbitt-Smith said at Conf42 DevOps 2023. Automate the creation and you have a pet factory.

## The grey layer that delivers nothing

His model of a cloud estate has three tiers. Apps are what the boardroom can name: the website, the shopping cart, customer service tools. Infrastructure should be a commodity you consume with an SLA from the cloud vendor. Sandwiched between them sits the grey layer of operational enablers: log aggregation, certificate issuers, security policy, monitoring, service mesh. That is where the DevOps or SRE team lives, and unless your business is building those products, it delivers zero business value. Worse, by running it yourself you assume you are more competent than your multi-billion-dollar cloud vendor and tear up the shared responsibility model you moved to the cloud for.

It also wrecks hiring. The job spec becomes Kubernetes plus a CKA, on AWS, with Linkerd in some places and Istio in others, a mix of pod security policy, Kyverno and OPA, Terraform, Helm, Jenkins and GitHub Actions in a monorepo. You are back to hunting unicorns, and each new hire brings their own favourite tools to the pile.

## A Helm chart horror story

The sharpest rant is about abstraction. Operators that create CRDs for other operators, mutating admission controllers, and Helm, which he calls a string-based templating engine where every community chart ends up exposing every parameter. His example: a nested chart maps a database replica count to a string value, a dependency that does not follow semver renames that value, and your three replicas silently become one. A plain YAML patch against the Deployment object, with a stable versioned API and schema validation, would never have done that.

## So what should you do?

"Bin it. Bin it all, kill it with fire, and then learn to love vanilla." Keep it simple, embrace the shared responsibility model, and "Make your cloud vendors do more than just provide compute." A cluster earns the right to live only if you can bring it back immutably from code without anyone noticing. It is not exciting, he admits, and magpie engineers who chase shiny things may find the job less fun.

## Who should watch

Platform and SRE leads deciding how much of the cluster add-on stack to own, and anyone whose cluster has a name. It is opinion rather than a migration guide, and it is short enough for a coffee break.

## Related Conf42 talks

- Lian Li on why [Kubernetes won't save you](https://www.conf42.com/Cloud_Native_2021_Lian_Li_kubernetes_wont_save_you) at Conf42 Cloud Native 2021.
- Abby Bangser on why [Kubernetes is a foundation, not a platform](https://www.conf42.com/Cloud_Native_2023_Abby_Bangser_platforms_tools_experiences_kubernetes_foundation) at Conf42 Cloud Native 2023.
- Chris Nesbitt-Smith again, on [proactive cluster autoscaling](https://www.conf42.com/Cloud_Native_2023_Chris_NesbittSmith_proactive_cluster_autoscaling_kubernetes) at Conf42 Cloud Native 2023.

[Watch Chris Nesbitt-Smith's talk](https://www.conf42.com/DevOps_2023_Chris_NesbittSmith_put_kubernetes_down)

[Watch the talk on YouTube](https://youtu.be/6-UTY50pGx8).

## Watch the talk

[Is It Time To Put Your Pet Kubernetes Down?](https://www.conf42.com/DevOps_2023_Chris_NesbittSmith_put_kubernetes_down) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
