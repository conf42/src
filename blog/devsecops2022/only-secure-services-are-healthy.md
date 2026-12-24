# Your SRE stack already has a place for security scans

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/only-secure-services-are-healthy

In short: Anais Urlichs (Aqua Security) at Conf42 DevSecOps 2022 on wiring Trivy scans into the Prometheus and Grafana stack SRE teams already run

SRE teams obsess over what a healthy service looks like and rarely ask whether it's a secure one. At Conf42 DevSecOps 2022, Anais Urlichs, Developer Advocate at Aqua Security and a CNCF ambassador, argues the two questions are the same question, and walks through ten steps for putting open source security scanning into the observability stack an SRE team already has.

Her one takeaway, in her words: "only secure services are healthy services," Urlichs said at Conf42 DevSecOps 2022.

## Where were the security tools?

The talk starts from her own SRE stint at a startup running tenant clusters inside superclusters across regions such as Frankfurt, New York and London. The observability stack was textbook: Prometheus, Grafana, Jaeger, Grafana Loki for logs, Helm and Terraform for management, GitLab CI/CD. The team gave a KubeCon North America 2021 talk about its operators and observability. What nobody talked about was security tooling; at one point an intern set up kube-bench, and that was about it.

So she lines up SRE goals against security goals. Scaling services means keeping them secure as replicas come and go. Visibility into what's deployed, where and by whom is also security posture. Reducing log noise maps onto reducing vulnerability fatigue. Runbooks for incidents can just as well define who does what when a critical CVE lands.

## Ten steps, one scanner

Her worked example uses Trivy, Aqua's all-in-one open source scanner (she stresses that everything she shows is free on GitHub, no sign-up). Trivy covers git repositories and filesystems, container images, Dockerfiles, IaC, Kubernetes manifests, SBOMs, AWS accounts and in-cluster scanning.

The steps, roughly:

1. **Understand your need.** Team size, industry and regulation, tech stack, company goals, budget and expertise all shape which tools fit. She borrows four needs from a Wise Engineering blog post: assign ownership of vulnerabilities, get a global view of the security state, build dashboards per audience, and stop making people learn yet another UI.
2. **Choose a scanner.** Tools differ in installation (CLI vs Kubernetes operator), scan coverage, integrations and audience. Be wary of anything that gets broad privileges inside your cluster and sends the results elsewhere.
3. **Set it up properly.** She runs the Trivy Operator via Helm in its own namespace plus CLI scans in CI/CD, and tests edge cases in a small environment first.
4. **Build a dashboard.** The operator writes its findings as Kubernetes custom resources - vulnerability, exposed secret, RBAC and config audit reports - which you can read as YAML and export as Prometheus metrics. Her community Grafana dashboard showed 175 vulnerabilities in the demo cluster.

Steps five to ten cover triage, alerting, correlating metrics, ownership, tuning and going beyond scanning.

## How do you avoid vulnerability hell?

175 findings is already more than anyone will read. She cites Alex Jones tweeting a scan with over 550 vulnerabilities, of which only three were critical. Her strategies: ignore everything but criticals at first, don't scan everything at once, filter to vulnerabilities that have a fix available (one Trivy flag), and split findings by team and application so each one has context and an owner. Ideally the person who already manages a resource owns its vulnerabilities.

## Why do vulnerabilities need alerts?

This is the sharpest point in the talk. You have to define deployment resources, or the app doesn't run and customers complain. Nobody has to define security scanning for the app to work; customers only notice security when their data leaks. That asymmetry is why she wants you to "make your vulnerabilities scream at you": alerts you can't ignore, then correlation between the vulnerability dashboard and the deployment dashboard, so a jump in criticals points straight at the new ReplicaSet that caused it.

Her final steps are cultural: don't roll out lots of new tools at once, reuse existing workflows and platforms, accept that the setup will differ for every team, and don't stop at scanning. Tracee, Aqua's runtime security and forensics tool, catches someone exploiting a misconfiguration rather than just the misconfiguration itself.

## Who should watch

SREs and platform engineers on Kubernetes who own Prometheus and Grafana and have been told security is now also their job. It's a practical, opinionated playbook built around one vendor's open source tools, so expect Trivy specifics rather than a tool comparison.

## Related Conf42 talks

- Adrian Gonzalez on [containing security in your containers](https://www.conf42.com/DevSecOps_2022_Adrian_Gonzalez_contain_security_containers), from the same event.
- Rob Richardson on [container scanning that runs fast and stays safe](https://www.conf42.com/DevSecOps_2021_Rob_Richardson_container_scanning_run_fast_stay_safe) at Conf42 DevSecOps 2021.
- Anthony Laiuppa on [vulnerability management for developers](https://www.conf42.com/DevSecOps_2024_Anthony_Laiuppa_vulnerability_management_developers).

[Watch Anais Urlichs's talk](https://www.conf42.com/DevSecOps_2022_Anais_Urlichs_cloud_native_security_sre_culture)

[Watch the talk on YouTube](https://youtu.be/x3RypTKyZqs).

## Watch the talk

[Integrating Cloud Native Security into the SRE culture](https://www.conf42.com/DevSecOps_2022_Anais_Urlichs_cloud_native_security_sre_culture) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
