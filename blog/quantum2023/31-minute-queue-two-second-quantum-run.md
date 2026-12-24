# A 31-minute queue for a 2-second run, and why quantum is still worth it

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/quantum2023/31-minute-queue-two-second-quantum-run

In short: Michal Jankowski (Objectivity, part of Accenture) at Conf42 Quantum Computing 2023 on why the quantum hype is justified and how to run a first PoC

Is quantum computing real or hype? Michal Jankowski of Objectivity, part of Accenture, answers both at Conf42 Quantum Computing 2023: the hype is huge, it is also justified, and the cheapest way to find out what it means for your business is a proof of concept on a cloud quantum service. He backs that with two Objectivity PoCs, one of which cut a manufacturer's production-planning calculation from 4 hours to 90 seconds.

Jankowski builds quantum services at a custom software house, so read the optimism in that light (he says as much himself). What makes the talk useful is that he shows the unglamorous mechanics, queue times and noisy results included.

## Can you really run code on a quantum computer today?

Yes, and without a credit card. He builds a one-qubit circuit in IBM Quantum Composer: initialise to zero, apply a NOT (X) gate, measure. The composer shows the OpenQASM 2.0 code and a simulated result before you even log in. Then he sends it to real hardware, the seven-qubit IBM Oslo, with more than 300 jobs ahead of his.

The result is a good reality check. The job waited about 31 minutes in the queue and ran for 2 seconds, executing the circuit 1,024 times. A perfect machine would return 1 every time; this one returned 1 roughly 95% of the time, the rest lost to noise and short coherence times. Classical computing says two plus two is four. Quantum computing, in his framing, says it is four with 95% or 99% probability, depending on the device.

## Why now and not in ten years?

He gives three reasons:

- **Quantum runs in the cloud.** Besides vendor clouds, Microsoft Azure Quantum offers six hardware providers (among them Toshiba, QCI, Rigetti, Pasqal and IonQ) billed by usage. For a consultancy, that turns a quantum PoC into one more line on the client's existing cloud invoice instead of a new procurement and legal review.
- **Vendors are hitting their roadmaps.** IBM and others keep shipping processors with more qubits, which buys room for error correction and bigger problems.
- **The focus has shifted to interconnecting processors.** He compares it to his own path from a Commodore 64 and an Intel 286 to multicore CPUs: at some point clock speed stopped mattering and architecture took over. He sees the same move in quantum.

He also cites the surveys: in IQM's State of Quantum 2022, 63% expected commercial quantum computing within five years and 90% expected their operations to be transformed by 2030; EY and Capgemini point in the same direction.

## How do you check whether a technology is real?

Before touching any code, he talked to organisations already using quantum devices and asked blunt questions: what has been done, is it delivering value, how hard is it to learn, how long did that take, are you still using it, how much does it cost? Only the answers convinced him to build a quantum division. It is a reusable checklist for any shiny technology, not just this one.

## What did the PoCs actually do?

The first came out of a pre-Christmas hackathon: plan the CEO's trip around Objectivity's offices to wish staff merry Christmas in person, balancing people's availability against flights and shuttles, with a choice to optimise for price, flight time or CO2. The problem goes to a D-Wave quantum annealer over an API and returns in seconds, which is the real point of the demo: quantum slots into an existing application like any other service.

The second was for a manufacturing customer whose production-planning optimisation took 4 hours on classical methods and blocked them from extending the model. The quantum approach brought the largest models down to 90 seconds and, more interestingly, produced multiple solution scenarios, so the customer can score what-if options instead of adding new dimensions to the model.

## What is the adoption path?

Four stages: awareness, discovery (a prioritised backlog of use cases and a business case to find a sponsor), PoC on real data, then production. His most honest point is about failure. "Even if you will be not successful with the quantum projects, there is a huge chance that you will figure out something that will increase the value of the classical solution to your organization," Michal Jankowski said at Conf42 Quantum Computing 2023.

His verdict: roughly two to five more years before the technology is mature for general purposes, good today for narrow optimisation cases, and at minimum it belongs on your radar.

## Who should watch

Engineers and tech leads who want to see what a first quantum job looks like end to end, and anyone asked to evaluate a quantum PoC. If you already submit jobs to IBM Quantum, the second half on the PoCs and adoption stages is the part for you.

## Related Conf42 talks

- Peter den Haan on [the state of play in quantum annealing](https://www.conf42.com/Quantum_Computing_2023_Peter_den_Haan_annealing_state_of_play), the hardware behind the trip planner.
- Myron Giannakis on [using Qiskit to create games](https://www.conf42.com/Quantum_Computing_2023_Myron_Giannakis_qiskit_to_create_games), a playful way into circuits.
- Daniel Goldsmith and Pippa Spencer-Williams on [getting started with quantum for business](https://www.conf42.com/Quantum_Computing_2023_Daniel_Goldsmith_Pippa_Spencer_Williams_business_benefits).

[Watch Michal Jankowski's talk](https://www.conf42.com/Quantum_Computing_2023_Michal_Jankowski_real_or_hype)

[Watch the talk on YouTube](https://youtu.be/KH-fPbummfI).

## Watch the talk

[Quantum computing — is it real or just hype?](https://www.conf42.com/Quantum_Computing_2023_Michal_Jankowski_real_or_hype) at Conf42 Quantum Computing 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
