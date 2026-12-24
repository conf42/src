# Statistical programming is the quiet engine of clinical trials

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/statistical-programming-speeds-clinical-trials

In short: Vamsi Upputuri of Gilead Sciences at Conf42 Python 2025 on how SAS, R and Python programmers turn trial data into regulator-ready evidence.

Bringing a drug from discovery to market takes somewhere between five and ten years, and a surprising share of that clock is spent on data. At Conf42 Python 2025, [Vamsi Upputuri](https://www.conf42.com/Python_2025_Vamsi_Upputuri_drug_development_python), Senior Statistical Programmer at Gilead Sciences, explained where statistical programming sits in that pipeline and why it decides whether a trial's results ever reach a regulator on time.

Set expectations first: this is an overview of the discipline, not a Python coding session. Python appears as one of three tools in the kit, next to SAS and R. If you write software and have never seen how pharma turns patient records into a submission, that is exactly the gap the talk fills.

## Three languages, three jobs

Upputuri frames the tooling as a history. SAS laid the foundation with validated procedures, audit trails and documentation, which is why it became the regulatory gold standard. R brought flexible statistical modelling, strong visualisation and a big package ecosystem, ideal for exploratory analysis. Python added machine learning, automated workflows and heavier data processing, especially for real-world evidence work. The point is not that one replaces the others: each covers a different part of the risk profile.

## Every trial phase asks a different question

The talk walks through phases one to four. Phase one is about safety, adverse events and dose tolerability. Phase two looks at safety and early efficacy in a small population. Phase three confirms efficacy in large groups. Phase four keeps watching long-term safety and real-world effectiveness, pulling in real-world data to catch safety signals.

Underneath all of them sits the same deliverable chain. Programmers turn the protocol into precise specifications, build SDTM and ADaM datasets following CDISC standards, and produce the tables, listings and figures (TLFs) that the statistical analysis plan calls for. Adaptive designs add dynamic sample-size calculations and treatment allocation, and interim analyses decide whether a study continues, changes or stops early. Plenty of engineers have shipped code with less riding on a single output table.

## Compliance failures cost months

The sharpest part is a pair of contrasting case studies. On the success side, Upputuri credits adaptive designs, real-time analysis and rolling submissions for compressing COVID-19 vaccine timelines, including running phase two and three at the same time. On the failure side, he describes an oncology trial whose submission slipped by six months because of CDISC compliance failures: inconsistencies in derived variables and missing documentation.

That second story is the one to remember. The analysis was not wrong in some deep scientific way; the paperwork around the data did not hold up. Submission artefacts like define.xml and the reviewer's guides, plus conformance checks with tools such as Pinnacle 21, exist to stop exactly that.

## Where the field is heading

The closing section lists four directions: real-world evidence from health records, claims and registries; decentralised trials fed by wearables and patient-reported outcomes; open-source R and Python under strict validation; and traceability through automated documentation and versioned environments. That last one will sound familiar to anyone who has argued for pinned dependencies and reproducible builds. Regulators, he notes, are writing guidance for complex designs, master protocols and validating AI and ML algorithms.

## Who should watch

Data engineers and Python developers thinking about moving into life sciences, and anyone supporting a biostatistics team who wants to know why they keep asking for audit trails. Experienced statistical programmers will know most of it already; the case studies are still a useful reminder to show a manager.

## Related Conf42 talks

- [Engineering the Future of Pharma: AI-Driven Platforms for Drug Discovery](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery) by Amit Taneja at Conf42 Platform Engineering 2024.
- [Building Clinical Research Platforms: From Manual Chaos to Automated Excellence](https://www.conf42.com/Platform_Engineering_2025_Lalitha_Potharalanka_research_clinical_manual) by Lalitha Potharalanka at Conf42 Platform Engineering 2025.
- [How API-Driven Architectures Deliver Faster Time-to-Market in Pharma](https://www.conf42.com/Machine_Learning_2025_Rishi_Nareshbhai_Lad_pharmaceutical_time_api) by Rishi Nareshbhai Lad at Conf42 Machine Learning 2025.

[Watch Vamsi Upputuri's talk](https://www.conf42.com/Python_2025_Vamsi_Upputuri_drug_development_python) or the [YouTube recording](https://youtu.be/G1hwvz3ky9s).

## Watch the talk

[Revolutionizing Clinical Drug Development with Python: Challenges and Compliance](https://www.conf42.com/Python_2025_Vamsi_Upputuri_drug_development_python) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
