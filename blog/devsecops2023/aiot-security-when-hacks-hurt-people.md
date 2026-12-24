# When AI hacks IoT, the outage has a body count

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/devsecops2023/aiot-security-when-hacks-hurt-people

In short: Susie Su (Signify (Philips Lighting)) at Conf42 DevSecOps 2023 on AIoT, the DevOps skills AI can't copy, and an 11-part map of AI security

A hacked website goes down. A hacked pipeline, power grid or car can kill someone. That is the core of Susie Su's talk at Conf42 DevSecOps 2023: Su, Global Software Operations Architect at Signify (Philips Lighting), argues that once AI moves into connected devices (AIoT, AI plus IoT), security stops being about uptime and money and starts being about physical safety, so the security model has to grow to match.

It is a broad, framework-style talk in three parts: what AIoT is, what it does to DevOps jobs, and what AI security should cover.

## What does AIoT look like in practice?

Su starts from her own industry. Her examples of AIoT include automated vehicles (Tesla, Waymo, Mobileye, Cruise, Baidu), smart cities with lighting, video surveillance and traffic monitoring, and manufacturing lines that use deep neural networks for quality checks.

The demo idea is a nice one for anyone who has fiddled with smart bulbs. Take a photo of the Black Forest, turn the image into lighting parameters the hardware understands, send the command, and your bedroom gets the same ambience. She points to OpenAI's DALL-E 3 as the kind of model that can now handle the image-to-parameters step. It is a small, friendly example, but it shows the chain that matters later: model output turns into hardware commands.

## Which DevOps work can AI actually take?

The middle section is about jobs, and Su doesn't sugar-coat it. Her slide compares the roles predicted ten years ago to be automated (telemarketers, bookkeeping clerks, receptionists, proofreaders) with today's list, which now includes coders, software engineers and data analysts. She frames current AI as roughly a Google level 3 software engineer.

Then she lists what it can't do, and it reads like a job description for a senior DevOps engineer:

- Handle intricate, open-ended problems, such as a migration across many departments with zero downtime for the running business.
- Show the depth of thought of a professional engineer who sees the whole lifecycle, from communication to Linux and networking.
- Think critically.
- Collaborate across teams: interpersonal skills, leadership, teamwork, work ethic.

On that last point she is blunt. "It's not like if it's just a machine, just because of your test, can understand what you really mean," Susie Su said at Conf42 DevSecOps 2023. Read that as: the hard part of DevOps was always people, and that is the part that stays.

## Why is IoT the scary part of AI security?

This is the section worth the watch. Su contrasts a software attack, which takes your website down or costs money, with an attack on IoT. "If AI hacked IoT industry is so horrible, it means it will kill someone," she said. Her slides place IoT security inside cybersecurity, next to network, cloud, endpoint and application security, and break it down into 5G networks, the Internet of Vehicles and industrial IoT, including industrial control systems. She walks through a timeline of real industrial control system incidents, with gas pipelines and nuclear facilities as the cases where one compromised device can hurt a whole city.

## What should AI security cover?

Drawing on ten years in cybersecurity and three in AI, Su proposes eleven areas. The useful bit is how each maps to a concrete technique:

- **Data security**: confidentiality, integrity, availability, encryption, access control, anonymised data.
- **Privacy preservation**: differential privacy (managed noise in the data) and federated learning (training spread over devices so raw data never leaves).
- **Information security**: the classic list, from application and cloud security to incident response, cryptography and disaster recovery.
- **Explainability and transparency**: transparent models are easier to audit and debug.
- **IoT security** and **human-AI interaction security**: preventing impersonation and the malicious use of AI output.
- **Model security**: adversarial perturbations, transfer attacks, white-box and black-box attacks.
- **Bias and fairness**: bias mitigation and fairness-aware learning.
- **Lifecycle security**: coding practices, regular updates and proper disposal of systems when a project ends.
- **Regulatory compliance**: GDPR, industry rules, ethical guidelines. Her point: relying on AI firms to be good-hearted is not a plan.
- **Hybrid AI-human security**: a human in the loop for threat detection and overall oversight.

The lifecycle item is the one most teams forget. Software gets switched off; a model that is still feeding devices needs to be retired on purpose.

## Who should watch?

Engineers in IoT, embedded and industrial settings who need a checklist for AI risk, and DevOps folks wondering where their job is heading. It is a taxonomy and a point of view, not a hands-on talk: no code and no tooling demo.

## Related Conf42 talks

- Andrey Slastenov on [IoT, 5G devices and DDoS threats](https://www.conf42.com/DevSecOps_2023_Andrey_Slastenov_iot_5g_devices_ddos_threat_landscape), also at Conf42 DevSecOps 2023.
- Jonathan Williams on [IoT security threats](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) at Conf42 DevSecOps 2021.
- Eugene Neelou on [MLSecOps for Software 2.0](https://www.conf42.com/DevSecOps_2022_Eugene_Neelou_ai_introducing_mlsecops_for_software_20) at Conf42 DevSecOps 2022.

[Watch Susie Su's talk](https://www.conf42.com/DevSecOps_2023_Susie_Su_revolution_iot_workforce)

[Watch the talk on YouTube](https://youtu.be/1aKjHVjQEfc).

## Watch the talk

[The Transformation of DevOps and InfoSec in AIoT](https://www.conf42.com/DevSecOps_2023_Susie_Su_revolution_iot_workforce) at Conf42 DevSecOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
