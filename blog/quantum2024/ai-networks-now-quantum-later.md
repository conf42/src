# AI runs the network today; quantum is the optimiser still on order

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/quantum2024/ai-networks-now-quantum-later

In short: Chaitanya Kadiyala (Arm) and Sadha Chilukoori (Meta) at Conf42 Quantum Computing 2024 on AI-run networks and where quantum optimisation fits next

Networks have outgrown the people who configure them by hand. At [Conf42 Quantum Computing 2024](https://www.conf42.com/Quantum_Computing_2024_Chaitanya_Kadiyala_Sadha_Chilukoori_quantum_network_management), Chaitanya Kadiyala, Director of Product Marketing at Arm, and Sadha Chilukoori, a data engineer at Meta, split network management into two eras: AI, which already predicts failures and tunes traffic, and quantum computing, which they pitch as the optimiser and the security layer that comes after.

It is a short, high-level talk, closer to a strategy briefing than an engineering session. No architecture, no code, no named deployments. What it does well is put the AI and quantum claims in the right order: one is shipping, the other is a roadmap item.

## Why can't humans keep running the network?

Kadiyala opens with scale. Demands on networks are growing exponentially, and "the traditional manual methods of network management are no longer sufficient to cope with the complexity and the scale of modern networks," Chaitanya Kadiyala said at Conf42 Quantum Computing 2024. Anyone who has diffed two router configs at 2am will not argue.

## What does AI already do for the network?

Chilukoori takes the middle section and walks through three wins, each with a figure. The talk doesn't say where the figures come from, so read them as the speakers' estimates:

- **Predictive maintenance.** Models predict disruptions with accuracy often up to 90%, so issues get fixed before users notice.
- **Self-optimisation.** Systems adjust to traffic loads in real time, the way a self-driving car adjusts to the road, with efficiency gains of over 30% compared with traditional methods.
- **Automation of routine work.** Cutting manual tasks reduces operational cost by roughly 25% and frees engineers for work that isn't toil.

The examples come from outside networking as well: streaming recommendations, cars that adapt to the road and predictive maintenance in factories. Every section ends with the same move: quantum computing could take this further, by analysing bigger datasets or by searching solution spaces classical machines can't cover.

## Where does quantum actually fit?

The second half is the quantum case, and it is more careful than the abstract suggests. Two applications stand out.

**Optimisation.** Routing, resource allocation and traffic management are combinatorial problems. Quantum algorithms could, for example, route data packets to minimise latency and maximise throughput. That's the honest version of the promise: a better solver for problems network engineers already have.

**Security.** Quantum cryptography offers the prospect of encryption that can't be broken by computation, and quantum-resistant algorithms are being developed because quantum computers could break today's encryption standards. For networks, that second point is the one with a deadline.

The talk is also clear about the limits: quantum computers are early, there are hard technical problems before wide adoption, and there's a shortage of skilled quantum engineers and quantum-specific software.

## What should a team do first?

Their roadmap is sensible and has nothing quantum about it: assess your current infrastructure, find the areas to improve, roll AI in by phases rather than in one go, and work with experienced providers. Keep quantum on the roadmap, not in the change window.

## Who should watch

Managers and architects who need a quick framing of AI and quantum in network operations for a planning conversation. Network engineers looking for implementation detail won't find it here; the related talks below go deeper on the quantum side.

## Related Conf42 talks

- Sam Samuel on [quantum communication challenges in scaling quantum computers](https://www.conf42.com/Quantum_Computing_2022_Sam_Samuel_communication_challenges_scaling_quantum), the networking problem inside the machine.
- Robert Slade on [what quantum computing means for security](https://www.conf42.com/Quantum_Computing_2022_Robert_Slade_implications_for_security).
- Gayathri Jeganmohan on [quantum-powered IoT security](https://www.conf42.com/Quantum_Computing_2025_Gayathri_Jeganmohan_quantum_iot_security).

[Watch the talk on YouTube](https://youtu.be/FVP-wFzJzA4).

## Watch the talk

[Quantum Computing: Revolutionizing Network Management with AI](https://www.conf42.com/Quantum_Computing_2024_Chaitanya_Kadiyala_Sadha_Chilukoori_quantum_network_management) at Conf42 Quantum Computing 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
