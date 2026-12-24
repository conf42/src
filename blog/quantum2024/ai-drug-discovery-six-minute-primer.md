# AI drug discovery in six minutes, and why the quantum part can wait

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/quantum2024/ai-drug-discovery-six-minute-primer

In short: Amit Taneja at Conf42 Quantum Computing 2024 on how machine learning trained on ChEMBL and PubChem cuts the decade and $2.6B behind a new drug

Bringing a new drug to market takes more than ten years and, by the industry's own count, upwards of $2.6 billion. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Amit_Taneja_quantum_advances_pharma), Amit Taneja, an engineering lead, gives a short, brisk primer on where machine learning attacks that bill: the screening and candidate-picking stage, before anyone pipettes anything.

Honest scope first. The title promises quantum computing and pharma; the talk itself is about AI. Quantum does not come up once. What you get is a compact map of AI-assisted drug discovery, a case study and a list of the problems that still stand in the way, all in about six minutes. Treat it as an overview for someone who hasn't followed the field, not as a methods talk.

## What is so expensive about finding a drug?

Time and failure. Taneja opens with the two numbers that frame the whole field. The process often takes "over a decade from initial discovery to market launch", and the money is worse: "the costs associated with bringing a new drug to the market are staggering, frequently exceeding over $2.6 billion per drug," Amit Taneja said at Conf42 Quantum Computing 2024.

Most of that cost is spent on candidates that never make it. Pick better candidates earlier and the whole pipeline gets cheaper. That is the entire pitch for machine learning here.

## Where does the training data come from?

From the big public chemistry and bioactivity databases: ChEMBL and PubChem. They are the reason this works at all. Decades of measured molecular interactions sit in them, which is exactly the labelled data that deep learning and reinforcement learning models need to predict how a molecule will bind to a target.

With models trained on that data you can do virtual screening and molecular docking at a scale no wet lab could match, ranking huge candidate libraries and only sending the promising ones to experiments. If you've ever tuned a search ranking, the shape is familiar: cheap model filters, expensive check confirms.

## Did the models find anything?

The case study is about cancer. A deep learning model applied to ChEMBL looked for inhibitors of key enzymes involved in cancer progression and flagged several that were previously unknown. Follow-up experimental assays confirmed high efficacy and favourable safety profiles, and the compounds are described as candidates for further clinical trials. The talk doesn't name the paper or the team behind the study, so take it as an illustration of the workflow rather than a result you can check from the video.

The headline claim is that AI can cut R&D costs dramatically: "AI can actually slash research and development costs by up to 70%," as Taneja puts it. He also lists faster time to market, quicker response to pandemics and new outbreaks, and a path to personalised medicine built around individual patient characteristics.

## What could go wrong?

The closing section is the most useful for engineers, because it is the part that stays true whatever the model architecture:

- **Data quality and standardisation.** Garbage in, plausible-looking molecules out.
- **Bias.** Models trained on skewed data produce skewed discovery.
- **Domain experts in the loop.** AI-generated insights need chemists and pharmacologists to validate them.
- **Regulation.** Approval processes were not designed with AI-discovered drugs in mind, and that is a new problem in its own right.

## Who should watch

Engineers and data people curious about pharma who want the vocabulary (ChEMBL, PubChem, virtual screening, docking) in one sitting. If you already work in computational chemistry, you can skip it. If you came for qubits, go to the related talks below.

## Related Conf42 talks

- Carlos Murilo Romero Rocha on [QC2, open-source software for quantum chemistry on quantum computers](https://www.conf42.com/Quantum_Computing_2024_Carlos_Murilo_Romero_Rocha_quantum_chemistry_software), the quantum half this talk leaves out.
- Amit Taneja's own follow-up on [AI-driven platforms for drug discovery](https://www.conf42.com/Platform_Engineering_2024_Amit_Taneja_pharma_aidriven_discovery) at Conf42 Platform Engineering 2024.
- Vamsi Upputuri on [clinical drug development with Python](https://www.conf42.com/Python_2025_Vamsi_Upputuri_drug_development_python), compliance included.

[Watch the talk on YouTube](https://youtu.be/2h0dSACnruk).

## Watch the talk

[Quantum Advances in Pharma: Bridging AI and Quantum Computing for Drug Discovery](https://www.conf42.com/Quantum_Computing_2024_Amit_Taneja_quantum_advances_pharma) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
