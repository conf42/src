# A bank's security pipeline that every release must pass and no team can edit

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/devsecops2021/bank-security-pipeline-nobody-can-bypass

In short: Manuel Schuller at Conf42 DevSecOps 2021 on a shared security pipeline that gates every bank release and an immutable bill of materials

Compliance at a bank works when the project team can't opt out of it and doesn't have to design it. At Conf42 DevSecOps 2021, Manuel Schuller, Senior DevOps Evangelist and DevOps Institute ambassador, describes how a bank he worked with split delivery into two pipelines: an application pipeline each team shapes as it likes, and one security pipeline, owned by transversal teams, that every release has to pass. The payback, in his fair-case model, came after five months.

## Why one pipeline per team doesn't scale in a bank

He sets the scene with three decades of release tooling: from job-based scripts, to pipelines with stages and access rights, to automated testing, approvals and audit trails, to model-based platforms that separate deployment from release. Each step answered a real problem. At enterprise scale in financial services the problem is spread: a central tools group making choices away from the people who ship, several clouds and Kubernetes flavours (OpenShift, Tanzu, Rancher), and business units with their own stacks, licences and release habits. Getting everyone to the same level of control by persuasion is hopeless.

So the bank quantified the cost of the status quo (spending, lack of visibility, morale, lost business and lost people) and modelled a return on investment. Not the best case, not the worst, a fair case, which broke even after five months of full use.

## What sits in the security pipeline?

Five stages agreed with the security people: development, integration, delivery, pre-production and production, each with scans and checks. The example tools are SonarQube, Checkmarx and an IQ server for dependency analysis, though he stresses any tool could slot in. The development stage starts with an entry check that the developer has done the security training, so they can read the findings, and ends with an exit gate that blocks delivery if the thresholds of three static analysis tools aren't met. Pre-production runs DAST and its own rules before anything moves on.

Three properties make it work. The checks are generic across technologies, they are flexible enough to cover each team's process, and they can change at any time, even between two deliveries. And the project team can't touch them. Manuel Schuller said at Conf42 DevSecOps 2021: "I cannot bypass these checks."

## How do two pipelines stay in step?

The application pipeline keeps whatever stages the department has used for years. The two are synchronised at the gates: to start the QA stage, the application pipeline waits for the security pipeline's integration checks to pass. The production handoff is where it gets serious. It requires a bill of materials, an entry in the CMDB, a check that this information is immutable, and an SKU, because at this bank nothing reaches production without one.

He notes the security pipeline isn't the only one. Other control pipelines run in parallel the same way, so a green light to production means every bank-level control has been met, whatever the department or technology.

## The bill of materials as yet another artifact

Since the US executive order of May 12, vendors have to publish a bill of materials for what they sell. Schuller treats the BOM as a meta-artifact describing every artifact used or generated to deploy the application, a nod to Unix's Yacc: yet another artifact. It used to describe how software was built; now it describes how software is released, including the results of every scan along the pipeline. Because that content grows over time, it has to be stored immutably so the audit trail survives. He calls it the single source of software delivery proof.

## Lessons learned

Three, on one slide. Implement now, even with a minimal set of tools, because the return is fast. Follow the state of the art company-wide, because competitors already do: CI five years ago, CD two years ago, release orchestration, DevSecOps and value stream management today. And let embedded controls spread the culture. Teams were wary at the start, afraid of the constraint. Manuel Schuller said at Conf42 DevSecOps 2021: "we have a queue of people asking to be embedded into the system."

The bottleneck now is onboarding capacity, not willingness.

## Who should watch

Platform and DevSecOps leads in banks, insurers and other regulated shops who need controls that apply across many teams without owning every team's pipeline. It is a process and lessons-learned talk, not a tool tutorial.

## Related Conf42 talks

- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at Conf42 DevSecOps 2022.
- Marek Najmajer and Aleksander Baranowski on [risk assessment beyond the SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment).
- Matt Jarvis on [continuous security pipelines](https://www.conf42.com/Cloud_Native_2021_Matt_Jarvis_conunuous_security_pipelines) at Conf42 Cloud Native 2021.

[Watch Manuel Schuller's talk](https://www.conf42.com/DevSecOps_2021_Manuel_Schuller_controlled_software_as_a_Transversal_Matter)

[Watch the talk on YouTube](https://youtu.be/aG88dghxb7Q).

## Watch the talk

[Controlled Software as a Transversal Matter: Every Software Released Automatically Complies with Control Standards](https://www.conf42.com/DevSecOps_2021_Manuel_Schuller_controlled_software_as_a_Transversal_Matter) at Conf42 DevSecOps 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
