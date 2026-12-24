# AI finds the molecule, platform engineering carries the data

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/ai-drug-discovery-needs-platform-plumbing

In short: Amit Taneja (UMB Bank) at Conf42 Platform Engineering 2024 on why AI drug discovery depends on pipelines, scalable compute and observability

A new drug costs more than $2.6 billion and takes over 12 years to reach patients. At Conf42 Platform Engineering 2024, Amit Taneja, Engineering Lead at UMB Bank, walks through how AI is cutting into both numbers, and argues that the models are only half the story: the other half is the platform underneath them.

It is a short, high-level tour, structured as a series of pairs. Each AI idea is followed by the platform engineering practice that makes it workable at scale.

## What is broken in traditional drug discovery?

Taneja names three problems: high cost, long timelines, and inefficiency, because traditional methods lean on experimental screening that is slow and expensive. His first platform answer is automation. Automated pipelines move data from one phase to the next without someone shepherding files between teams, which cuts manual intervention and the waiting that comes with it.

## Which AI methods does he cover?

Four, each in a sentence or two:

- **Deep learning**: CNNs and RNNs analysing chemical and bioactivity data.
- **Virtual screening**: evaluating large chemical libraries to find high-potential compounds.
- **Molecular docking**: simulating how a drug will bind to its target.
- **Generative models**: designing novel molecules for a specific therapeutic purpose.

He also cites AI models predicting success rates above 80%. The platform pairing here is scalable cloud infrastructure that grows with the dataset, plus CI/CD for models, so every improvement is tested and deployed quickly instead of sitting between training and production.

## What do the case studies show?

Two well-known ones. Exscientia and Sumitomo Dainippon Pharma used AI to create an immuno-oncology molecule in eight months, against a typical four to five years, and took it into clinical trials faster than traditional timelines. The second is Halicin, an antibiotic effective against drug-resistant bacteria, found after AI screened over 6,000 compounds.

Taneja reads both through a platform lens. For the Exscientia molecule, automated processes, large-dataset handling and integrated research tools shortened the timeline. For Halicin, he points to a data-oriented architecture with centralised data pipelines that let the models screen compounds efficiently.

## Where does it get hard?

The challenges list is honest: data quality (the models are only as good as large, accurate, comprehensive datasets), model interpretability, and the fact that AI predictions still have to survive rigorous lab validation. On the platform side, he adds observability and monitoring of data flow and model performance, so problems in the models show up before they contaminate results, and resource optimisation that scales compute and storage with demand without the bill running away.

His closing line is the thesis of the talk: "the success of AI in drug discovery is heavily dependent on robust platform engineering," Amit Taneja said at Conf42 Platform Engineering 2024. Looking ahead, he expects platforms to become collaboration environments where data scientists, biologists and chemists work on the same data.

One note on scope: the abstract promises AI slashing development costs by 70%. That figure does not come up in the talk itself, which sticks to the numbers above.

## Who should watch

Platform and data engineers who have been asked to support a research or life-sciences team and want the vocabulary: virtual screening, docking, generative chemistry, and where pipelines and CI/CD fit around them. It is a primer, not a detailed architecture session, and it is about 15 minutes well spent if the domain is new to you.

## Related Conf42 talks

- Vamsi Upputuri on [drug development with Python](https://www.conf42.com/Python_2025_Vamsi_Upputuri_drug_development_python) at Conf42 Python 2025.
- Amit Taneja's own [quantum advances in pharma](https://www.conf42.com/Quantum_Computing_2024_Amit_Taneja_quantum_advances_pharma) at Conf42 Quantum Computing 2024.
- Harpreet Singh on [AI for pharmaceutical drug launch promotions](https://www.conf42.com/Prompt_Engineering_2024_Harpreet_Singh_druglaunch_promotions_pharmaceutical).

[Watch Amit Taneja's talk](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery)

[Watch the talk on YouTube](https://youtu.be/fhU-skCt8FE).

## Watch the talk

[Engineering the Future of Pharma: AI-Driven Platforms for Drug Discovery](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
