# Retire the giant Jenkins box and let spot agents scale from zero

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/jenkins-on-spot-fleets

In short: Valera Bronshtein (Memphis{dev}) at Conf42 Incident Management 2022 on replacing one oversized Jenkins server with EC2 spot fleets that idle at zero

Every startup has the Jenkins server that started small and grew into a monster nobody dares reboot. At Conf42 Incident Management 2022, Valera Bronshtein, Head of DevOps at Memphis{dev}, showed how his team split theirs into a small coordinator plus EC2 spot fleets in Auto Scaling groups that sit at zero instances most of the month, and took the CI bill from about $1,016 a month to well under $100.

It is a short, practical war story with a live demo, not a survey of CI tools. Memphis{dev} builds an open source real-time data processing platform, and like most startups it set up its first CI quick and dirty.

## How did one Jenkins become a problem?

They installed Jenkins and used it as it was, without much configuration. It worked, until builds got slower and the disk filled too fast. So they kept scaling it up into what he calls the Jenkins ninja: a c5a.8xlarge with 32 vCPUs and 64 GB of RAM, on demand, all month. The next size up was 64 vCPUs, and he didn't want to go there.

The big box brought three problems:

- **Single point of failure.** One broken build can take down every other pipeline, which is tolerable on a Tuesday and much less so in the middle of a release.
- **No parallelism.** One build eats all the resources, or two builds both want MongoDB on the same port, and the rest wait in line.
- **Endless monitoring.** The CI server is effectively production for the DevOps team, so someone has to watch it all the time.

## Why not just run it on spot?

He priced it: the same c5a.8xlarge as a spot instance all month comes to around $427 instead of $1,016. But a single spot instance gets reclaimed exactly when you need it, which by Murphy's law means in the middle of a release. He has been there and does not recommend it.

## Turning one ninja into many

The goals were high availability, parallel builds for a shorter time to market, and a dedicated compute node per pipeline type, so a nightly backup job doesn't run on a 32-core machine. On availability he is refreshingly unsentimental about agents: if a pipeline kills a node, throw it away. As he put it at Conf42 Incident Management 2022, "I want to destroy it and create another one."

The flow:

1. Someone clicks Build Now in the Jenkins UI.
2. The pipeline is pinned to a fleet group, and the EC2 Fleet plugin talks to AWS.
3. The fleet maps to an Auto Scaling group, which starts the right launch template with its instance type, network and security groups.
4. The launch template's user data script installs the build's prerequisites (the right Java version, Node.js libraries) and raises an OK flag when it's done.
5. A prefix start-agent command on the Jenkins side checks for that flag, every five seconds or so, and only then starts the pipeline on the new agent.

The detail worth stealing: the Auto Scaling group can list several acceptable instance types, so when one spot type isn't available it picks another and the pipeline never notices.

## What does the bill look like after?

The heavy fleet still uses c5a.8xlarge spot instances, but its minimum and desired capacity are zero. Valera Bronshtein said that "on a day to day basis I have zero instances up." His deliberately pessimistic model - four release peaks a month, five spot instances each, four hours of intensive work per instance - comes to about $40.65 a month. In practice, he said, peaks use two or three instances for less time.

He pre-empts the obvious objection: the coordinator is still running all month. True, but it is now a t3.medium (2 vCPUs, 4 GB) on demand at about $35 a month, and since it only runs plugins and routes pipelines to fleets, he says a t3.micro would do. Add the two together and you're at roughly $76 against $1,016 - a cut of more than 90%, and one that grows as the build load does.

## The demo

Two pipelines that both back up a GitHub repository: one bound to the big fleet (capped at five instances) for builds, end-to-end tests and image work, and one bound to a small fleet (capped at two) of t2/t3-class instances for cron jobs. He shows the cloud configuration in Jenkins (region, credentials, Auto Scaling group name, the OK-flag check) and the two Auto Scaling groups in AWS, then runs both pipelines; the small fleet scales up from zero and the instance removes itself a few minutes after the job finishes.

## Who should watch

Anyone still paying for a large always-on Jenkins controller that does the building itself. It is AWS- and Jenkins-specific, and the numbers are his own estimates from the AWS pricing calculator, so run your own. The incident-management connection is indirect: fewer single points of failure in the pipeline means fewer release-day incidents.

Related talks: [Ankit Jain on automating merges to keep builds healthy](https://www.conf42.com/Incident_Management_2022_Ankit_Jain_automate_merging_keep_builds_healthy), [Maksymilian Kalek on AWS cost efficiency](https://www.conf42.com/Cloud_Native_2025_Maksymilian_Kalek_aws_cost_efficiency), and [Michael Levan on cost and resource optimisation](https://www.conf42.com/Kube_Native_2023_Michael_Levan_cost_resource_optimization).

[Watch Valera Bronshtein's talk](https://www.conf42.com/Incident_Management_2022_Valera_Bronshtein_build_lowcost_cicd_solution_aws)

[Watch the talk on YouTube](https://youtu.be/Tq4_HQmXT68).

## Watch the talk

[How to build low-cost CI/CD solution on top of AWS](https://www.conf42.com/Incident_Management_2022_Valera_Bronshtein_build_lowcost_cicd_solution_aws) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
