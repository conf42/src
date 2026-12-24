# No security team? Four controls and the tools you already pay for

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/devsecops-without-a-security-team

In short: Roman Zhukov (Intel) at Conf42 DevSecOps 2022 on how a DevOps team without security staff can cover SAST, SCA, secrets and vulnerability scans

A full secure development lifecycle has a long list of controls, and a small company with no security staff will implement none of them if it tries to do all of them. At Conf42 DevSecOps 2022, Roman Zhukov, Product Security Manager at Intel, offers the short version: four controls - static analysis, software composition analysis, roles and secrets, and vulnerability scanning - plus two bonuses, mostly using features already built into GitHub or GitLab and free open source tools.

His abstract pitches this as cheap automation that addresses 80% of the security concerns in a development pipeline. He speaks for himself, not Intel, and says up front there's no marketing in it.

## Is security really the thing slowing you down?

He opens by knocking down five myths R&D teams hold about security: that security people and their tools are aliens, that it's security versus features, that yet another vulnerability won't get exploited, that security has no clear metrics, and that it's boring. His counter is that security done inside DevOps speeds delivery up.

The example everyone remembers is Log4Shell. Without DevSecOps, by his slides: three days of inventory just to learn whether you're affected, a week for an out-of-cycle release including approvals, tests and scans, and the bonus surprise of third-party dependencies nobody had updated in years. With continuous security in place, stored scan logs and a known component list, inventory takes a day and the out-of-cycle release two or three.

He also cites Veracode's State of Software Security report from February 2022 for the most common bug classes, which have barely changed in decades: buffer overflow and underflow, error and input handling, crypto implementation, and web classics like CRLF injection, XSS and SQL injection.

## Which four controls first?

A heavyweight SDL is right for big companies; he points to Intel's own SDL and its 2021 white paper on software supply chain threats. A popular industry diagram counts 17 DevSecOps controls. For everyone else, he picks four: SAST, SCA, roles and secrets, and vulnerability scanning.

His first rule: "don't try to buy and to implement a lot of security tools," Zhukov said at Conf42 DevSecOps 2022. Look at what your development platform already does. On GitHub that means CodeQL for static analysis, Dependabot (and Renovate) for dependencies, built-in secret scanning, role management, and the security overview, much of it free for open source projects. GitLab has its own equivalents. Turning these on costs small teams almost nothing.

## What if you need more than the built-ins?

His free and open source list, with the caveat that free plans vary by language and use case:

- **Static analysis:** SonarQube (free plan), Bandit for Python, RIPS for PHP, Semgrep for C#, Go, Java, JavaScript, Python and Ruby. He prefers tools built for your specific language - one size doesn't fit all.
- **SCA:** Snyk and Debricked (free plans), OWASP Dependency-Check and Dependency-Track, and Intel's open sourced CVE Binary Tool for binaries, an area he says lacks good tools.
- **Secrets:** GitGuardian (free plan), Gitleaks, Whispers, detect-secrets, and Vault for secrets management.
- **Vulnerability scanning:** OpenVAS, Nmap with extensions, ThreatMapper, Nuclei and OWASP ZAP.

The point of the list is that these tools are developer-centric, easy to automate in a pipeline, and don't need deep security expertise to run.

## The two bonuses

**Containers and Kubernetes.** Pick base images responsibly (scratch, distroless or busybox), verify them with Docker Bench, Clair or OpenSCAP, and check Cosign or Docker Content Trust signatures. Follow Docker's security guidance and the OWASP cheat sheet, lint with Hadolint, Dockle, Trivy or KubeLinter, run rootless and avoid privileged containers. Make sure secrets are really gone from YAML, image layers, Helm charts, environment variables and even release notes. At runtime, apply the Kubernetes, OpenShift, Rancher or NSA/CISA hardening guides, plus a service mesh, OPA, Calico, Falco and Kube-bench.

**Trusted artifacts.** SLSA (Supply-chain Levels for Software Artifacts) asks you to keep provenance: metadata on how, when and by whom each artifact was built. He argues SLSA level 2 is not a big deal for most teams, since it needs version control, a scripted build on a build service, and authenticated, service-generated provenance. SLSA GitHub Actions automate the provenance, in-toto handles attestation and Cosign signs and verifies.

## Who should watch

DevOps engineers and engineering leads at small and mid-sized companies who've been handed security with no security hire. It's a curated checklist with links, not a deep technical talk, and that's exactly what makes it useful as a starting point.

## Related Conf42 talks

- Sven Ruppert on [quick wins in DevSecOps](https://www.conf42.com/DevSecOps_2021_Sven_Ruppert_Quick_Wins_DevSecOps) at Conf42 DevSecOps 2021.
- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable), from the same event.
- Peter De Tender on [GitHub Dependabot and CodeQL](https://www.conf42.com/DevSecOps_2025_Peter_De_Tender_github_dependabot_codeql) at Conf42 DevSecOps 2025.

[Watch Roman Zhukov's talk](https://www.conf42.com/DevSecOps_2022_Roman_Zhukov_fit_sec_into_devops_security_team)

[Watch the talk on YouTube](https://youtu.be/ZM58CbLxICw).

## Watch the talk

[How to fit Sec into DevOps without Security team](https://www.conf42.com/DevSecOps_2022_Roman_Zhukov_fit_sec_into_devops_security_team) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
