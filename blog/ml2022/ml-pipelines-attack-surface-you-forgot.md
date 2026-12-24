# Your ML pipeline is an attack surface, not just a workflow

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/ml-pipelines-attack-surface-you-forgot

In short: Joshua Arvin Lat (NuWorks Interactive Labs) at Conf42 Machine Learning 2022 on how ML systems get hacked and the layers that stop it

A model file you downloaded can open a port on your training server. Joshua Arvin Lat, CTO of NuWorks Interactive Labs, AWS Machine Learning Hero and author of Machine Learning with Amazon SageMaker Cookbook, spends his Conf42 Machine Learning 2022 talk showing where ML systems get compromised, then lists the defences, most of them cheap or free.

The examples lean on AWS (SageMaker, EC2, Lambda, Amazon Inspector), but the attack paths apply to any cloud or a rack in the basement.

## Best practices are not a security test

Joshua's starting point is that following best practices does not make a system secure; testing it does. He compares it to load testing: nobody should promise a client 100 concurrent users without running the load test, and nobody should claim a system is secure without scanners and assessment tools that check the assumption.

He also explains why security rarely gets attention. Companies rank short-term and long-term financial objectives and customer happiness first, and he estimates that 90% to 95% of a team's focus goes there. Compliance, security and operational excellence fall to the bottom of the list, right up to the breach that makes customers stop trusting the company.

## Think like the attacker in the DMZ

The core of the talk is the cybersecurity attack chain. An attacker given five servers starts with what is visible and reachable, exploits a weakness, escalates privileges, moves laterally toward the servers that talk to the databases, then exfiltrates passwords and data, and uses compromised machines to attack the next ones. Phishing an employee is just another way in. The practical consequence: whatever sits in the public subnet, the DMZ, is high risk and gets the most layers.

## Where ML-specific payloads hide

Then he maps that thinking onto the ML workflow. A data scientist's Jupyter notebook runs on infrastructure, pulls in libraries, packages, custom code and datasets. Each of those is a place for a payload. His example: a malicious dependency or pre-built model that, once loaded, opens port 4000 so the attacker can connect and run commands as if the machine were their own. If the instance's IAM role is too generous, that attacker can now delete or create resources, with no API keys needed.

Training jobs and inference endpoints have the same problem at a different layer. Custom container images built by someone else, the dataset, the custom code and the configuration are all inputs.

"So be very careful because these input parameters are also the areas where your hacker might insert a payload or a malicious script," Joshua Arvin Lat said at Conf42 Machine Learning 2022.

Even a container that is clean today will collect known vulnerabilities as its libraries age. And serverless does not mean unhackable: a Lambda function behind API Gateway still runs your code, and your code can still be vulnerable. Pipelines inherit all of this plus the orchestration tool itself, whether that is an ML service or open source tooling on Kubernetes.

## The defences, in order of usefulness

- **Network isolation.** An XGBoost training job has no reason to call the internet. With isolation on, a malicious payload cannot phone home, exfiltrate data or fetch more scripts, while nodes in a distributed training cluster still talk to each other.
- **Manual approval in CI/CD.** Fully automated pipelines with nobody looking can ship code that redirects your users to a malware site.
- **Automated vulnerability management.** Amazon Inspector scans servers and container images from the inside on every change, so a vulnerable library is caught before deployment. Expect 1,000 or 5,000 findings, and budget time to triage which ones are exploitable and which fixes break the app.
- **Infrastructure as code.** Layered templates for resources, network and security config let you spin up separate environments for penetration testers and load tests, and roll security changes through staging before production.
- **Account action monitoring and least-privilege IAM.** Collect and analyse logs fast, and assume a weak password like 123456 will be found.

He also argues for training teams on the last 50%: the scaling, troubleshooting and hardening that turn something working on a laptop into a production system.

## What does all this cost?

Joshua splits cost into infrastructure and people. Do the free items first (network isolation and a sane IAM configuration often cost nothing), then justify the paid ones. For people, he suggests something like 80% builders to 20% maintainers, and planning ahead, since security vendors and audits usually mean long-term contracts.

## Who should watch

ML engineers and data scientists who deploy their own models, and platform teams inheriting an ML stack. Security specialists will find the attack-chain material familiar; the value is in the ML-specific entry points.

## Related Conf42 talks

- Joshua Arvin Lat on [pragmatic ML engineering with Amazon SageMaker](https://www.conf42.com/Machine_Learning_2021_Joshua_Arvin_Lat_Pragmatic_Machine_Learning_and_ML_Engineering_Amazon_SageMake) at Conf42 Machine Learning 2021.
- Madalina Burci on [security at your fingertips](https://www.conf42.com/Machine_Learning_2021_Madalina_Burci_Security_at_your_fingertips) at Conf42 Machine Learning 2021.
- Josh Stella on [cloud security and IAM](https://www.conf42.com/Cloud_Native_2021_Josh_Stella_security_iam) at Conf42 Cloud Native 2021.

[Watch Joshua Arvin Lat's talk](https://www.conf42.com/Machine_Learning_2022_Joshua_Arvin_Lat_hacking_securing_systems_environments)

[Watch the talk on YouTube](https://youtu.be/lR3xPifpHSc).

## Watch the talk

[Hacking and Securing Machine Learning Systems and Environments](https://www.conf42.com/Machine_Learning_2022_Joshua_Arvin_Lat_hacking_securing_systems_environments) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
