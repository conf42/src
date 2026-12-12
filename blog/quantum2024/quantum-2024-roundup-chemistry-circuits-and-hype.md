# Conf42 Quantum Computing 2024: chemistry first, circuits second, hype last

Conf42 Blog, 2024-06-28. https://www.conf42.com/blog/quantum2024/quantum-2024-roundup-chemistry-circuits-and-hype

In short: The Conf42 Quantum Computing 2024 roundup: 14 talks on quantum chemistry and materials, high-level circuit programming, the hardware stack and AI next door.

[Conf42 Quantum Computing 2024](https://www.conf42.com/quantum2024) went out on June 27 with 14 talks, and the most convincing ones had a specific molecule, circuit or operator in mind. Chemistry and materials science came up again and again as the place quantum computers earn their keep first. The tooling talks were about not writing gates by hand. The physics talks were refreshingly honest about what is still unsolved. Around them sat a ring of AI, cloud and security sessions, which made for a mixed but rarely dull day.

## Why does chemistry keep coming up?

Because molecules are quantum systems already, so simulating them is the obvious first job. [Carlos Murilo Romero Rocha](https://www.conf42.com/Quantum_Computing_2024_Carlos_Murilo_Romero_Rocha_quantum_chemistry_software) of the Netherlands eScience Center introduced qc2, a modular open-source package that connects classical quantum chemistry calculators to quantum computing libraries such as Qiskit Nature and PennyLane, so variational methods like VQE can run without writing the plumbing yourself. It was the most practical talk of the day for anyone who has a molecule and a quantum SDK and wants them to talk.

[Baran Ozdemir](https://www.conf42.com/Quantum_Computing_2024_Baran_Ozdemir_quantum_computing_technology) of OZFengineering ran the relationship in both directions: quantum computers help materials science, and materials science (two-dimensional materials among them) decides how stable future quantum hardware can be. [Amit Taneja](https://www.conf42.com/Quantum_Computing_2024_Amit_Taneja_quantum_advances_pharma) took the pharma angle, where a new drug still takes more than a decade from discovery to market, and showed how machine learning trained on public compound databases like ChEMBL and PubChem shortens the early stages, with bias and ethics as the open problems.

## Stop writing gates by hand

[Vincent van Wingerden](https://www.conf42.com/Quantum_Computing_2024_Vincent_van_Wingerden_programming_quantum_circuits) of Classiq argued for the same move classical programming made decades ago. Instead of placing gates one by one, you describe what the circuit should achieve and a synthesis engine produces a circuit optimised for the specific machine. Anyone who has hand-tuned qubit counts against circuit depth will recognise the appeal.

[Archit Srivastava](https://www.conf42.com/Quantum_Computing_2024_Archit_Srivastava_principium_hardware_ecosystem) of o9 Solutions widened the picture to the whole hardware stack. A quantum computer is more than the dilution refrigerator in the photos: there are qubit architectures, control electronics, logic-level compilation and circuit and hardware optimisation. He put the global market at around $500 million in 2021, expected to reach about $1.7 billion by 2026, and spent time on India's national quantum mission.

## The physics is still unfinished

[Pranav Srikanth](https://www.conf42.com/Quantum_Computing_2024_Pranav_Srikanth_quantum_phase_operator) of QuGain Quantum Technologies picked the best kind of conference topic: a problem that has resisted solution for a century. Defining a proper phase operator for a quantum harmonic oscillator has been awkward since Dirac's attempt in 1927, and the talk walks through the later proposals and why none of them fully settled it. It matters for quantum optics and quantum information, and it is a useful corrective for anyone who thinks the theory is all done and only the engineering remains.

[Rich Niemiec](https://www.conf42.com/Quantum_Computing_2024_Rich_Niemiec_quantum_entanglement_future) of Viscosity told the entanglement story from the 1927 Solvay debates onwards, then looked ahead to quantum-accelerated AI, robots and the regulation question nobody has answered yet.

## Quantum out in the world

[Komal Pandya](https://www.conf42.com/Quantum_Computing_2024_Komal_Pandya_quantum_warfare_advancements) sorted military quantum technology into computing, communication and sensing, from quantum key distribution to quantum clocks and quantum radar, along with the cryogenics and miniaturisation problems that still keep much of it in the lab. [Chaitanya Kadiyala](https://www.conf42.com/Quantum_Computing_2024_Chaitanya_Kadiyala_Sadha_Chilukoori_quantum_network_management) of Arm and Sadha Chilukoori of Meta looked at AI-run network management, where predictive models already flag disruptions ahead of time, and where quantum optimisation could fit next.

## The AI and cloud talks next door

A good third of the programme wasn't about qubits at all. [Alex Harris](https://www.conf42.com/Quantum_Computing_2024_Alex_Harris_strokes_keystrokes) of Adadot treated developer performance like sports analytics, with a causal AI model looking for what actually makes teams faster. [Akshay Sekar](https://www.conf42.com/Quantum_Computing_2024_Akshay_Sekar_revolutionizing_cybersecurity_ai) of Intuit catalogued attacks on generative AI, from data poisoning and model inversion to adversarial and backdoor attacks, and how AI helps with governance, risk and compliance. [Karan Khanna](https://www.conf42.com/Quantum_Computing_2024_Karan_Khanna_cloud_ai_scalability) of Coupang mapped IaaS, PaaS, SaaS and serverless onto ways of deploying GenAI.

[Karthik Jataprole](https://www.conf42.com/Quantum_Computing_2024_Karthik_Jataprole_cloud_security_automation) of Workday split cloud security automation between Terraform for provisioning and Chef for configuration, and [Nitish Mehrotra](https://www.conf42.com/Quantum_Computing_2024_Nitish_Mehrotra_quantum_systems_future) of Meta covered adaptive web components built mobile first, with server-side rendering, design systems and accessibility.

## Thanks to the partners

The event ran with [StarterAI](https://www.starterai.dev/) as newsletter partner and [HockeyStick](https://www.hockeystick.show/) as podcast partner, alongside media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Media 7](https://media7.com/) and [Infosec Conferences](https://infosec-conferences.com).

Every talk is on the [Conf42 Quantum Computing 2024 page](https://www.conf42.com/quantum2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrDz3yQjZzF6xNcyFhIKtoDj). The series continued with [Conf42 Quantum Computing 2025](https://www.conf42.com/quantum2025).
