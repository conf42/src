# Cloud security in layers, from zero trust to post-quantum crypto

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/zero-trust-cloud-security-layers

In short: Sandeep Batchu of Microsoft at Conf42 Python 2025 on zero trust, IAM, ML threat detection, micro-segmentation and compliance automation for cloud apps.

Once your workloads live in someone else's data centre, the network perimeter stops meaning much. At Conf42 Python 2025, [Sandeep Batchu](https://www.conf42.com/Python_2025_Sandeep_Batchu_secure_cloud_applications), Principal Software Engineer at Microsoft, made the case for treating cloud security as a stack of layers, starting with zero trust and identity and reaching out to quantum-resistant encryption and automated compliance.

Worth knowing before you start: this is an architecture-level overview. It does not show Python code or libraries, so come for the security model and the vocabulary, not for snippets.

## Trust nothing by default

Batchu frames the problem with the attack surface that cloud adoption brings: more sophisticated attacks and no traditional perimeter. He cites industry statistics that 94 percent of enterprises rely on cloud services and that most enterprise data is now created and processed in the cloud, which makes it the obvious target.

His answer starts with zero trust. Older models assumed anyone inside the network was trustworthy; zero trust assumes no user or device is trusted by default. The core principles he lists are continuous verification, least-privilege access for both users and applications, and micro-segmentation to stop attackers moving sideways once they are in.

## Identity is the new perimeter

The identity and access management section turns those principles into controls. Role-based access control assigns permissions by responsibility, so people and services touch only what they need. Adaptive authentication weighs risk signals such as device, location and behaviour before deciding how hard to challenge a login. Policy enforcement restricts access for compliance, and multi-factor authentication combines passwords, biometrics and one-time codes. None of this is new, which is exactly why it is still the place most breaches start.

## Let the models watch the logs

Manual threat detection, he argues, is slow and error-prone, and gets worse with scale. Machine learning helps in two ways: behaviour analytics learns what normal looks like for users and applications and flags deviations, and threat-intelligence models learn from large volumes of known attack patterns to predict new ones.

## Segment the network, prepare the crypto

Micro-segmentation divides the network into isolated segments with their own controls, limiting what an attacker can do after breaching one. Batchu points to software-defined network policies and VLAN controls as the implementation tools.

Two forward-looking items close the technology section. Quantum-resistant encryption prepares for a time when quantum computers could break today's public-key schemes; starting the transition early, he argues, makes it manageable. Blockchain-backed audit trails make logs immutable, so tampering is detectable, and decentralised verification removes a single point of failure.

## Serverless and compliance as code

The last layer is operational. Serverless platforms abstract the infrastructure and make security monitoring easier to automate; Batchu attributes faster incident response to that automation. Continuous compliance automation replaces manual audit preparation with ongoing checks against regulations such as GDPR, CCPA and HIPAA, cutting the human error that creeps into spreadsheet-driven audits. He quotes large reductions for both; as with the opening statistics, they are presented as industry figures rather than a single system's results.

## Who should watch

Engineers and architects new to cloud security who want one map of the main defensive layers, or leads preparing a security roadmap who need a structured list. Security specialists will know each layer already.

## Related Conf42 talks

- [Beyond Perimeters: Implementing Zero Trust at Enterprise Scale](https://www.conf42.com/Platform_Engineering_2025_Naveen_Kumar_Birru_perimeters_zero_trust) by Naveen Kumar Birru at Conf42 Platform Engineering 2025.
- [Cloud Network Segmentation in pursuit of Zero Trust](https://www.conf42.com/Platform_Engineering_2023_Atif_Siddiqui_cloud_network_segmentation_in_pursuit_of_zero_trust) by Atif Siddiqui at Conf42 Platform Engineering 2023.
- [Locking Down the Security of IAM](https://www.conf42.com/Cloud_Native_2021_Josh_Stella_security_iam) by Josh Stella at Conf42 Cloud Native 2021.

[Watch Sandeep Batchu's talk](https://www.conf42.com/Python_2025_Sandeep_Batchu_secure_cloud_applications) or the [YouTube recording](https://youtu.be/LdFluW-oExg).

## Watch the talk

[Secure by Design: Resilient Cloud Applications with Python](https://www.conf42.com/Python_2025_Sandeep_Batchu_secure_cloud_applications) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
