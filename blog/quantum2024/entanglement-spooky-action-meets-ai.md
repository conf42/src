# Einstein's spooky action, Bohr's comeback and why it matters for AI

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/quantum2024/entanglement-spooky-action-meets-ai

In short: Rich Niemiec (Viscosity) at Conf42 Quantum Computing 2024 on entanglement, from the 1927 Solvay debates to quantum-accelerated AI and robots

Rich Niemiec, Chief Innovation Officer at Viscosity, opens his Conf42 Quantum Computing 2024 talk at the 1927 Solvay conference and ends it with Boston Dynamics' robot dog. In between he argues that entanglement, the effect Einstein refused to accept, is about to become the engine under generative AI. It is a wide-angle keynote, part physics history lesson and part tour of where AI and robotics are heading, rather than a technical walkthrough.

## Who was arguing with whom?

The story starts with the photo everyone has seen: Einstein, Schrödinger, Pauli, Bohr and Born in one room. Niemiec retells the famous exchange, with Einstein insisting God does not play dice and Bohr answering, as Niemiec quoted him at Conf42 Quantum Computing 2024, "Einstein, stop telling God what to do."

Einstein's objection became the EPR paper (Einstein, Podolsky and Rosen), which called quantum theory incomplete. Bell later turned the argument into something you could test, and John Clauser ran that test in 1972 with polarised photons from calcium atoms. Clauser got the Nobel Prize for it in 2022. Entanglement turned out to be real. Einstein was wrong, just very late in finding out.

## What is entanglement, in plain words?

Niemiec keeps the definitions short. Two particles interact so that neither can be described on its own any more: measure one electron as spin up and its partner comes out spin down. A qubit sits in a superposition of 0 and 1 until it is measured. When that fragile state breaks you get decoherence, which is where most quantum computer errors come from. He gives a sense of how fast that is improving: superposition lasted 1.75 seconds in 2008 and 3 hours by 2013, once researchers learned to run colder.

His red-and-white-ball analogy does the rest. Entangle two balls, move them a galaxy apart, look at one, and the other is already the opposite colour. Then the punchline physicists settled on: "Now, what physicists have said is these particles aren't communicating across this large distance." No signal, just correlation, so relativity survives. His summary line, said at Conf42 Quantum Computing 2024: "With quantum entanglement, it's no longer spooky action at a distance, it's correlation at a distance."

One caution if you watch it: the talk goes further and describes quantum teleportation as a way to move ones and zeros instantly across the world. Standard teleportation protocols also need an ordinary classical message, so no useful data travels faster than light. Take that section as a picture of the idea, not a networking design.

## Why should an AI engineer care?

Here the talk turns to the algorithms. Shor's algorithm for factoring, which underpins internet security, and Grover's algorithm for unstructured search both run far faster on quantum hardware than the best classical alternatives. Niemiec adds k-nearest-neighbour search, the workhorse behind vector indexes in AI apps, and the variational quantum eigensolver as candidates for quantum speed-ups, plus a possible boost for reinforcement learning.

His scale argument goes through address spaces: 8-bit gave us 256 directly addressable values, 32-bit gave us 4 GB, 64-bit gives 16 exabytes. Then the quantum jump: just 512 qubits span 2^512 states, well past a googol. Three qubits already cover all eight 3-bit states at once until measured. He cites Google's claim that a calculation estimated at 47 years on classical hardware ran in 6 seconds on its quantum machine.

The timing is the point. Uber took 70 months to reach 100 million monthly users, Instagram 30, TikTok 9, ChatGPT 2. Niemiec's bet is that quantum hardware arrives just as AI demand is exploding.

## Where does it go from there?

The second half is a futurist's tour: robots with faces and expressions doing dangerous jobs, AI recreations of historical figures, vector embeddings in Oracle's database (find a house like this one, in another city, under a certain price), virtual reality replays of past conferences, implants, and the Black Mirror version of all of it, from ransomware on connected appliances to hacked pacemakers. He closes on ethics, sentience and the Sophia robot, and with a call to use the moment well.

## Who should watch

Anyone who wants the entanglement story told with history and humour, and leaders looking for a broad view of how quantum, AI and robotics might meet. If you want circuits, error-correction maths or benchmarks, this is not that talk; the physics is there to set up the bigger picture.

## Related Conf42 talks

- Michal Jankowski asks [whether quantum computing is real or just hype](https://www.conf42.com/Quantum_Computing_2023_Michal_Jankowski_real_or_hype) at Conf42 Quantum Computing 2023.
- Robert Slade on [quantum computing's implications for security](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security), the Shor's-algorithm side of the story.
- Karthiganesh Durai on [quantum machine learning](https://www.conf42.com/Quantum_Computing_2023_Karthiganesh_Durai_qml_next_big_thing).

[Watch Rich Niemiec's talk](https://www.conf42.com/Quantum_Computing_2024_Rich_Niemiec_quantum_entanglement_future)

[Watch the talk on YouTube](https://youtu.be/UI4rQc-VOxE).

## Watch the talk

[Entanglement and a Quantum Computing Future](https://www.conf42.com/Quantum_Computing_2024_Rich_Niemiec_quantum_entanglement_future) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
