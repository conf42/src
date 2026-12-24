# The SRE job in hybrid quantum-classical neural networks is the handoff

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/sre2025/the-sre-job-in-hybrid-quantum-classical-networks

In short: Karthikeyan Rajamani, Lead SRE at Thomson Reuters, explains hybrid quantum-classical neural networks at Conf42 SRE 2025 and what SREs would need to run them.

How do you put a dashboard on a qubit? Karthikeyan Rajamani, Lead SRE at Thomson Reuters, ends his Conf42 SRE 2025 talk on that kind of question. The talk explains hybrid quantum-classical neural networks (HQCNNs), models that hand part of the work to quantum circuits and the rest to classical hardware, and then asks what reliability engineering looks like when half your system obeys quantum mechanics.

Set expectations: about two thirds of the talk is a quantum and HQCNN primer, and the SRE section comes at the end. It is a forward-looking talk about systems that today run mostly in labs, which Rajamani says plainly.

## Why mix quantum and classical at all

Quantum computing brings superposition (a qubit can be zero, one or both until observed), entanglement (one qubit's state tied to another's at any distance) and the ability to model states in Hilbert spaces. Classical computing brings the mature GPU stack behind today's neural networks. The hybrid pattern: pose the problem classically, encode it into quantum states, compute, then return and validate the result classically. Rajamani opens by pointing to recent quantum chips from Google (Willow) and Amazon as the reason this is getting practical attention.

## Parameterised circuits are the trainable part

The building block is the parameterised quantum circuit: quantum gates with tunable parameters. A feature map encodes classical features into quantum states, for example as amplitude or phase. The circuit runs a forward pass, results go back to the classical side for backpropagation, and gradient descent adjusts the circuit parameters in a quantum-classical feedback loop. Training steps he lists are circuit initialisation, parameter optimisation, error mitigation, and evaluation against a known classical benchmark.

Applications he highlights include medical imaging diagnostics, drug discovery, personalised medicine combining clinical, environmental and genomic data, financial modelling, and supply chain optimisation.

## The problems are physical, not just software

The challenges section is candid. Qubits suffer decoherence and stay unstable; error mitigation is still work in progress; scaling is hard. Barren plateaus, where gradients vanish as circuits get deeper, are a known training problem for parameterised circuits. And the classical-quantum interface creates data transfer bottlenecks that hybrid algorithms must keep to a minimum.

## What an SRE would own

The last section is the reason it was at an SRE conference. Rajamani's list of reliability concerns:

- **Handoffs** between classical and quantum are a point of failure, so interfaces must not lose or distort data.
- **Observability** of quantum state, quantum noise, decoherence and latency, plus model drift, has no ready-made tooling.
- **Error mitigation** when encoding or handoff goes wrong.
- **Deployment and orchestration** of new models into quantum environments, which may need techniques nobody has written yet.
- **Repeatability under load**: consistent results even when heavily loaded, and scaling quickly on demand.

He closes with references from IBM on parameterised circuits and reliability, and a University of Texas at Austin result on using classical computers to test whether quantum-generated numbers are truly random.

## Who should watch

SREs and ML engineers who want a readable introduction to HQCNNs and a first list of operational questions. If you want production war stories, there are none yet; this is a map of the territory ahead.

## Related Conf42 talks

- Anushree Nagvekar on [quantum computing and edge AI](https://www.conf42.com/Quantum_Computing_2025_Anushree_Nagvekar_quantum_edge_ai) at Conf42 Quantum Computing 2025.
- Abhigyan Mishra on [algorithms for quantum benefit in the NISQ era](https://www.conf42.com/Quantum_Computing_2023_Abhigyan_Mishra_algorithms_quantum_benefit_nisq_era).
- Abhinav Chunchu on [quantum software development](https://www.conf42.com/Rustlang_2024_Abhinav_Chunchu_quantum_software_development_computing).

[Watch Karthikeyan Rajamani's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Karthikeyan_Rajamani_site_reliability_quantum)

[Watch the talk on YouTube](https://youtu.be/GsR69tPgC20).

## Watch the talk

[Site Reliability at the Quantum Frontier: Ensuring Robustness in Hybrid Quantum-Classical Neural Networks](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Karthikeyan_Rajamani_site_reliability_quantum) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
