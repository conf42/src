# Security as code in Jenkins, and why the design phase is cheapest

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/security-as-code-in-jenkins-pipelines

In short: CGI's Sarathe Krisshnan Jutoo Vijayaraghavan at Conf42 Machine Learning 2025 on security as code in Jenkins pipelines and the adoption curve.

A vulnerability caught at design costs about $25 to fix; the same bug found in production costs about $75,000. Sarathe Krisshnan Jutoo Vijayaraghavan, Senior Consultant at CGI Technologies, put that 3,000-fold gap at the centre of his Conf42 Machine Learning 2025 talk on security as code in Jenkins. The argument: write security controls as versioned, reviewed, tested code inside the pipeline, and speed and safety stop being opposites.

## Controls are artifacts too

With 15 years in CI/CD automation and infrastructure as code, Vijayaraghavan treats security exactly like infrastructure. Controls are codified, version-controlled and peer reviewed. They follow shift-left, moving checks to the start of the lifecycle. And they are immutable: defined once and deployed identically to every environment. He cites research that immutable security controls bring 94% fewer misconfigurations across environments and 78% less compliance verification effort.

## What goes in the Jenkinsfile

The implementation section maps four integrations onto a declarative Jenkins pipeline:

- **Security scanning stages**: SAST, software composition analysis, DAST and container scanning, triggered on every build.
- **Policy as code**: security requirements expressed declaratively and enforced automatically across environments.
- **Secret management**: secure credential storage and retrieval so nothing sensitive leaks through the pipeline.
- **Compliance verification**: compliance rules as code, validated during execution, with feedback to developers.

The figures he gives for why each matters: automated scanning finds vulnerabilities 17 times faster than periodic manual reviews, SAST surfaces an average of 26 potential issues per thousand lines, third-party dependencies make up around 80% of modern application code, and container scanning prevents 60% of incidents that stem from unscanned images.

## People change more than tools

The organisational section is where the talk earns its time. Security teams move from gatekeepers to enablers, spending far less time on manual checks; developers resolve most security issues themselves with the right tooling. He is candid about the obstacles too: tool integration is the top technical hurdle, with only 36% of security tools offering APIs good enough for CI/CD; 82% of organisations report a skills gap; auditors in regulated industries are often unfamiliar with automated controls; and both security staff and developers resist, for opposite reasons.

His adoption journey is a useful planning aid: a resistance phase in the first 90 days, targeted pilots with two or three baseline tools up to day 180, broad rollout of SAST, DAST and SCA by the end of year one, and optimisation after that, where false positives drop sharply. High performers set up a centre of excellence, invest about 32 hours of security training per developer per year and reward secure coding.

## Where AI comes in

Despite the title, AI is the closing chapter rather than the core. He sketches the next stage as security chaos engineering and continuous verification inside the pipeline, followed by AI-driven predictive vulnerability detection, automated remediation suggestions and context-aware policies. Watch it for the Jenkins security-as-code playbook; the ML part is a forward look.

## Who should watch

DevOps and platform engineers running Jenkins who need to add security without adding a week to every release, and security leads building the business case. The cost-of-delay numbers will work well in a slide deck.

## Related Conf42 talks

- Sarathe Krisshnan Jutoo Vijayaraghavan on [policy as code in Jenkins](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Sarathe_Krisshnan_Jutoo_Vijayaraghavan_enhancing_security_comp), the companion talk.
- Christoph Hartmann (Mondoo) on [how to implement security as code](https://www.conf42.com/Cloud_Native_2023_Christoph_Hartmann_security_as_code).
- Sheshananda Reddy Kandula (Adobe) on [automating mobile security assessments with MobSF and Jenkins](https://www.conf42.com/DevOps_2025_Sheshananda_Reddy_Kandula_mobile_security_automation).

[Watch Sarathe Krisshnan Jutoo Vijayaraghavan's talk](https://www.conf42.com/Machine_Learning_2025_Sarathe_Krisshnan_Jutoo_Vijayaraghavan_security_jenkins)

[Watch the talk on YouTube](https://youtu.be/F4VNRCGLpCM).

## Watch the talk

[AI-Driven Security as Code in Jenkins: Pioneering DevSecOps for 2025](https://www.conf42.com/Machine_Learning_2025_Sarathe_Krisshnan_Jutoo_Vijayaraghavan_security_jenkins) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
