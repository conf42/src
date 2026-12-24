# Redundancy buys reliability and a bigger attack surface

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/redundancy-grows-the-attack-surface

In short: Kalyan Dhokte (Cognizant Technology Solutions) at Conf42 DevSecOps 2022 on why SREs should own security in the pipeline, chaos experiments included

Every replica you add for availability is one more thing an attacker can poke. Kalyan Dhokte, Practice Head for SRE in Digital Engineering at Cognizant Technology Solutions, argued at Conf42 DevSecOps 2022 that this is exactly why security belongs on the SRE's plate: reliability already means protecting systems from unauthorized attacks, so in practice SRE ends up implementing the DevSecOps principles anyway.

It is a framework talk with a case study at the end, not a tour of one tool. The useful part is how concretely he maps SRE habits (toil reduction, SLOs, chaos engineering, blameless postmortems) onto security work.

## Where do reliability and security pull in opposite directions?

He names two trade-offs that anyone who has run production will recognise. "While redundancy is going to increase the reliability, it also increases the attack surface," Kalyan Dhokte said at Conf42 DevSecOps 2022. The second is logging: verbose logs shorten MTTR during an incident, and those same logs are a target for attackers. His point is not to pick a side but to strike the balance deliberately, rather than discover it during a breach.

The backdrop is complexity. Microservices, service meshes, serverless and continuous delivery mean the system changes faster than anyone can hold it in their head. His slide of complexity sources reads like a year of on-call: Kubernetes upgrades, WAF and firewall outages, expired certificates, misconfigurations, regulatory audits, changing deployment tools. You can't simplify a system without changing it, and changing it adds complexity, so his advice is to navigate it, with security context applied to every change.

## Why do DevSecOps programmes fail?

He lists the symptoms bluntly. Teams blame security for slowing projects down and route around it. "Security reviews of new applications take weeks and then also produce little actionable information." Authentication and authorization behave inconsistently across products. Large parts of the portfolio carry vulnerabilities nobody has found, and the vulnerability list grows as more applications reach production.

The diagnosis: misaligned teams, every team reinventing the security and reliability wheel, both disciplines brought in too late, and not enough automation. The remedy is to embed SREs in development teams, create shared standards and accelerators, and automate security scans, observability and resiliency testing.

## What does the pipeline look like?

He lays out a full plan-to-monitor stack, with value stream management on top: threat modelling and resilient design patterns at planning, IDE security plugins and pre-commit hooks while coding, SAST at build, DAST and chaos security experiments at test, then policy compliance, scheduled audits, fuzz testing, WAF, pen testing and automated security monitoring in production. He also stresses not starting from scratch: document the people, process and tools you already have, then adapt them.

## The case study: YAML validation and security chaos

Three pieces stand out. First, a threat modelling tool at the plan stage. Second, a YAML validator plugin in an Azure pipeline that checks Kubernetes manifests against a security context schema before release: run as non-root, read-only root file system, privilege escalation set to false. Failures go straight back to the developer as a report.

Third, security chaos engineering with tools like Chaos Slinger and Gremlin. Two scenarios are described step by step. In one, the tool picks network security groups tagged for chaos, randomly opens or closes ports, and the team checks whether the security center raises an alert. In the other, it flips an S3 bucket ACL from allow to deny and watches AWS CloudWatch and the security center for the event. The test categories follow STRIDE-like lines: spoofing, tampering with data stores like S3, RDS and Redshift, data leaks through default security groups, denial of service, privilege escalation, and assigning a public IP to an internal resource.

The underlying idea is a nice one: the experiment doesn't only test the system, it tests whether your detection notices. If nobody gets paged when a port opens, that's the finding.

He closes with automated root cause analysis dashboards that use anomaly detection and suspect ranking built with Python and scikit-learn, and the Andrew Widdowson line that "SRE work is like being a part of the world's most intense pit crew."

## Who should watch

SRE leads and platform teams being asked to take on security, and security teams wondering how to get SREs on side. It is broad rather than deep; the chaos scenarios and the security context validator are the parts you can copy on Monday.

## Related Conf42 talks

- Anaïs Urlichs on [cloud native security and SRE culture](https://www.conf42.com/DevSecOps_2022_Anais_Urlichs_cloud_native_security_sre_culture) at the same event.
- Aaron Rinehart and David Lavezzo on [cyber chaos engineering](https://www.conf42.com/Chaos_Engineering_2021_Aaron_Rinehart_David_Lavezzo_cyber_chaos_engineering) at Conf42 Chaos Engineering 2021.
- Darren Richardson on [threat modelling CI/CD environments](https://www.conf42.com/DevSecOps_2022_Darren_Richardson_threat_modelling_cicd_environments).

[Watch Kalyan Dhokte's talk](https://www.conf42.com/DevSecOps_2022_Kalyan_Dhokte_role_of_sre)

[Watch the talk on YouTube](https://youtu.be/97ugw8qXkis).

## Watch the talk

[Role of SRE in DevSecOps](https://www.conf42.com/DevSecOps_2022_Kalyan_Dhokte_role_of_sre) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
