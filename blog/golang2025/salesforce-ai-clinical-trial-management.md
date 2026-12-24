# Where Salesforce AI fits in clinical trial management

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/salesforce-ai-clinical-trial-management

In short: Harsha Vardhan Reddy Yeddula at Conf42 Golang 2025 on generative AI and Salesforce in clinical trial management: patient matching, documents, supply chains.

Clinical trials fail quietly long before the science does: not enough eligible patients, protocol amendments, sites running out of the drug. At Conf42 Golang 2025, Harsha Vardhan Reddy Yeddula, a software professional with 17 years in IT, surveyed how generative AI and Salesforce's AI capabilities apply to clinical trial management systems (CTMS), from patient recruitment and regulatory documents to supply chains and site resourcing.

Set expectations: this is a domain survey for life-sciences IT, and Go isn't part of it. There's no code or architecture diagram to copy; the value is a map of where AI touches a trial's lifecycle.

## Recruitment is the bottleneck worth automating

Harsha spends the most time on finding the right patients. Matching algorithms read electronic health records to identify eligible candidates, and natural language processing pulls clinical details out of unstructured medical notes, the part of a record that usually defeats keyword search. He argues AI-driven recruitment enrols several times more of the eligible pool than manual methods, and that predicting enrolment patterns shortens site selection.

He also covers EHR integration as a data-silo problem: AI helps move information between different EHR systems so trial teams see a fuller picture of each patient.

## Documents, compliance and the paperwork tax

The generative AI piece is mostly about documents. Connecting Salesforce data to large language models produces customised reports, and natural language generation drafts standard trial reports and regulatory submissions, with humans reviewing the output. Alongside that sit automated HIPAA compliance monitoring and real-time threat detection on trial data. In a regulated industry, cutting documentation time is the kind of win that pays for the project.

## Trials have a supply chain too

A less obvious section covers logistics. Machine-learning models forecast site-specific supply needs to cut stockouts and hold less inventory; reinforcement learning optimises delivery routes across international sites; and predictive maintenance keeps cold-chain products within temperature limits. Anyone who has watched a trial stall because a site ran out of investigational product will appreciate that this gets its own slide.

## Simulation before the first patient

Harsha also covers AI-powered trial simulations and protocol optimisation: predicting outcomes and patient responses to reduce early-phase enrolment needs, and assessing patient burden across a few hundred protocol factors to predict dropout risk. Resource forecasting per site rounds it out.

## Read the numbers as estimates

The talk is full of percentages for accuracy, error reduction, satisfaction and timelines. To his credit, Harsha says partway through that these figures come from research and proofs of concept and may vary in real deployments. Take him at his word and treat them as hypotheses to test in your own pilot.

## Who should watch

Developers and architects working on CTMS, CRM or data platforms in pharma and life sciences who want a quick inventory of AI use cases across a trial. If you're after implementation detail on Salesforce objects or model choices, you'll need to go further than this talk.

## Related Conf42 talks

- [Vamsi Upputuri on clinical drug development with Python](https://www.conf42.com/Python_2025_Vamsi_Upputuri_drug_development_python), with the compliance challenges that come with it.
- [Amit Taneja on AI-driven platforms for drug discovery](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery).
- [Harsha Vardhan Reddy Yeddula on Azure Machine Learning for document management](https://www.conf42.com/Machine_Learning_2025_Harsha_Vardhan_Reddy_Yeddula_azure_document_management), the speaker's companion talk on the documents side.

[Watch Harsha Vardhan Reddy Yeddula's talk](https://www.conf42.com/Golang_2025_Harsha_Vardhan_Reddy_Yeddula_life_sciences)

[Watch the talk on YouTube](https://youtu.be/_2kXFTNXB3I).

## Watch the talk

[Generative Artificial Intelligence for Life Sciences](https://www.conf42.com/Golang_2025_Harsha_Vardhan_Reddy_Yeddula_life_sciences) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
