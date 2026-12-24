# VPS or Docker? How to choose, and what one migration saved

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/chaos2025/vps-vs-docker-hosting-tradeoffs

In short: Vivek Kumar at Conf42 Chaos Engineering 2025 compares VPS hosting with Docker and Kubernetes, with the Swoo app's move from 85 to 67 EC2 instances.

Giving every service its own server feels tidy until you look at the CPU graphs. At Conf42 Chaos Engineering 2025, [Vivek Kumar](https://www.conf42.com/Chaos_Engineering_2025_Vivek_Kumar_apps_vps_docker), a software engineer who lists his employer simply as FAANG, compared traditional VPS hosting with Docker containers and walked through the Swoo app's migration to Docker and Kubernetes, which took it from 85 EC2 instances to 67 and cut its AWS bill by 20 percent.

It's an introductory talk, a good fit for teams still running one app per VM who are weighing whether containers are worth the learning curve.

## Apartments and shipping containers

Kumar's analogies do the heavy lifting. A VPS is a rented apartment in a big building: your own space with dedicated CPU, RAM and storage, but you share the physical structure. Docker is your belongings packed in a container you can move anywhere: the app and its dependencies in one portable unit that runs the same on a laptop, a test server and production.

The comparison that follows is the standard one, stated clearly:

- **Isolation.** A VPS runs a full operating system, so one crashing or compromised server doesn't touch the others. Containers share the host kernel and get process-level isolation, which is lighter but less robust. Kumar is fair about this trade-off.
- **Resources.** A full OS per VPS is heavy; containers share the host OS and start fast because there's no OS to boot.
- **Portability and deployment.** Containers move between environments without reconfiguration; VPS setups tend to need manual configuration per server, which drifts.
- **Scaling.** VPS scaling often means provisioning another server by hand; containers plus an orchestrator scale out on demand.

## Productivity is the underrated win

The section on teams makes a point that cost discussions skip. With hand-configured VPS environments, developers burn time on setup and fight differences between dev and production. Standardised container images mean faster onboarding and smoother CI/CD, so more time on code and less on works-on-my-machine archaeology.

## The Swoo migration

The case study is the concrete part. Swoo ran on 85 EC2 instances, each dedicated to one service such as search, user management or authentication, each provisioned with fixed resources whether it used them or not. As the app grew, that meant idle CPU and RAM, high costs and awkward scaling. The team moved to Docker and Kubernetes, packed services onto 67 instances with the same performance, and saw a 20 percent drop in AWS costs. Kubernetes gets credit for the autoscaling and self-healing that make the denser packing safe.

## When a VPS is still fine

Kumar doesn't declare VPS dead. A simple application with stable traffic may be perfectly served by one. Dynamic scaling or a microservice architecture is where containers pay off. Weigh infrastructure cost, scaling cost and the complexity of running the platform you pick.

## Best practices, both sides

For VPS: use configuration management like Ansible or Puppet, and monitor resource use. For Docker: multi-stage builds for smaller images, regular image updates for security patches, and an orchestrator. His migration advice is incremental: assess and refactor services so they containerise cleanly, build a small prototype first, use Docker Compose to test multi-container setups, wire images into CI/CD, train the team, add monitoring (ELK, Prometheus), and migrate gradually with a hybrid period.

## Who should watch

Small teams and startups on VMs deciding whether to containerise, and engineers who need a clear explainer to share with a manager. If you already run Kubernetes in production, this is a refresher, though the Swoo numbers are a handy reference for a cost conversation.

## Related Conf42 talks

- [From Lift-and-Shift to Kubernetes: A Two-Phase DevOps Modernization](https://www.conf42.com/DevOps_2026_Harris_Baskaran_kubernetes_modernization_containers) by Harris Baskaran at Conf42 DevOps 2026.
- [Optimizing Cache Usage in Docker Builds](https://www.conf42.com/Cloud_Native_2025_Eti_Ijeoma_docker_cache_efficiency) by Eti Ijeoma at Conf42 Cloud Native 2025, once your images exist and builds get slow.
- [Azure Container Apps – serverless container apps in action](https://www.conf42.com/Cloud_Native_2023_Bojan_Vrhovnik_azure_serverless_container_apps) by Bojan Vrhovnik at Conf42 Cloud Native 2023, a middle ground if you'd rather not run Kubernetes.

[Watch Vivek Kumar's talk](https://www.conf42.com/Chaos_Engineering_2025_Vivek_Kumar_apps_vps_docker) or the [YouTube recording](https://youtu.be/I_NX6O4pDOM).

## Watch the talk

[Hosting Applications on VPS vs Docker: Key Differences and Best Practices](https://www.conf42.com/Chaos_Engineering_2025_Vivek_Kumar_apps_vps_docker) at Conf42 Chaos Engineering 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
