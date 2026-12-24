# From testing circuit boards to DevOps - learn the concepts before the tools

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/kubenative2022/electronics-engineer-to-devops-career

In short: Megha Kadur (TechWithMegha) at Conf42 Kube Native 2022 on switching from electronics to DevOps, and what she wishes she had learned first

Most people switching into DevOps start by asking which tools to learn. Megha Kadur, a tech YouTuber behind TechWithMegha, did the same, and her Conf42 Kube Native 2022 talk is about why that is the wrong first question. She came from about three years in electronics and communication engineering, testing product and component specifications, with no IT background, and her advice is to understand what DevOps is solving before collecting Jenkins, Docker and Kubernetes badges.

This is a career story plus a DevOps primer, aimed squarely at people at the start of the path. Experienced engineers will know every concept in it; the useful part for them is a clear picture of what a newcomer finds hard.

## Why DevOps exists, in her framing

Kadur took a step back after drowning in search results about tools and cloud providers, and started from a plain software release cycle: idea, planning, code, test, package, deploy, monitor. Then the problems that cycle tends to produce: changes that are hard to track, slow manual testing, incremental builds that are hard to manage, inconsistent environments, and the blame game, where development says the code works on their machine and operations says the environment is fine.

Megha Kadur said at Conf42 Kube Native 2022: "DevOps is not a particular team nor a person. It's the state of mind and we work in collaboration to solve the issues and deliver the product on time."

## The concepts, mapped to tools

The middle of the talk is the map she built for herself, concept first and tool second:

- **Version control**: Git, with GitHub for hosting and collaboration. Her verdict: you will need it for your entire DevOps journey, so learn it.
- **Cloud**: AWS, GCP and Azure. She started on Azure and found the concepts carry over; mostly the names and interfaces change.
- **Infrastructure as code**: CloudFormation, Google Deployment Manager, Azure Resource Manager. The benefits she lists are speed, lower cost, efficiency and consistency, because a configuration file deployed again and again does not make the mistakes a manual process does.
- **Containers**: Docker, packaging software with its dependencies so it runs the same in dev, QA and production.
- **Orchestration**: Kubernetes, explained from cluster to node to pod, including that a container that dies in a pod gets restarted.
- **Configuration management**: Ansible, Chef, Puppet, SaltStack.
- **CI/CD**, which she calls the backbone of DevOps: Jenkins first for her, then Azure build and release pipelines, with CircleCI, Drone and GitHub Actions as alternatives.
- **Monitoring and logs**: Grafana, Prometheus, the ELK stack, Splunk.

## What she wishes she had known

The last section is the one worth sending to anyone planning the same move:

- **Learn a programming language.** On her first project her build and release pipeline kept failing with different errors, and without programming knowledge she could not tell whether the code or her pipeline configuration was at fault.
- **Understand the concepts before the tools.** Tools get you through the interview checklist; concepts let you relate tools to problems and actually bring the DevOps culture to a project.
- **Learn a scripting language.** Several pipeline steps needed scripts, and she had to learn scripting on the job to write them.
- **Communicate and collaborate.** Technical knowledge you cannot convey does not help much, and she had to work on this deliberately early on.

## Who should watch

People in another engineering discipline, or fresh graduates, wondering whether DevOps is reachable without an IT background. Also worth sharing with whoever mentors juniors: the pipeline story is exactly the kind of blocker that a short explanation from a senior can save weeks on.

## Related Conf42 talks

- Utibeabasi Umanah's [introduction to GitOps with Argo CD](https://www.conf42.com/Kube_Native_2022_Utibeabasi_Umanah_gitops_argocd), a good next step, at the same event.
- Rupesh Kumar and Andrew Foster on [Humana's DevOps journey](https://www.conf42.com/DevOps_2023_Rupesh_Kumar_Andrew_Foster_humana_devops_journey) at Conf42 DevOps 2023, the same transformation seen from an enterprise.
- Tomas Fernandez on [technical writing as a career path](https://www.conf42.com/DevSecOps_2023_Tomas_Fernandez_technical_writing_ai_career_path), for the communication half of her advice.

[Watch Megha Kadur's talk](https://www.conf42.com/Kube_Native_2022_Megha_Kadur_become_devops_engineer)

[Watch the talk on YouTube](https://youtu.be/u-odNsW5qvI).

## Watch the talk

[How Did I Become Devops Engineer!](https://www.conf42.com/Kube_Native_2022_Megha_Kadur_become_devops_engineer) at Conf42 Kube Native 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
