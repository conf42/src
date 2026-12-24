# Recycling fails at the screwdriver, and AI robots aim to fix that step

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/ai-robots-for-product-disassembly

In short: Lav Kumar (Salesforce) at Conf42 Machine Learning 2024 on AI-guided robots that take products apart so more materials can be recovered for a circular economy

The weak link in recycling is often not the furnace or the sorting line but the step before: taking the product apart without wrecking what is inside. At Conf42 Machine Learning 2024, Lav Kumar, Lead Member of Technical Staff at Salesforce, argued that AI-guided robots doing that disassembly are what make a circular economy practical, and put the gain at up to 50% better material recovery.

It is a short overview talk on an industrial problem, unusual for an ML conference, and it is more vision than engineering detail.

## Why is disassembly the hard part?

Modern products are dense, glued and mixed. Lav Kumar said at Conf42 Machine Learning 2024: "For instance, an average smartphone contains over 60 different elements". Many of them, rare earth metals included, are essential and hard to recover. When components are difficult to separate, they get discarded, which loses revenue and sends more to landfill.

The traditional answer makes it worse. Shredding an old laptop mixes metals and plastics, contaminates the recyclable fractions and lowers the quality of what comes out. And many products are designed with no thought for how they will come apart, which matters because, as he puts it: "Research indicates that up to 80% of a product's environmental impact is determined at the design stage."

## What do the robots actually do?

He describes robots driven by GPT-based systems combined with vision and haptic sensors. Concretely:

- Machine learning models trained to recognise the different screws and fasteners in electronics, so they can be removed without damaging components.
- AI that optimises the disassembly sequence of a complex product to minimise damage and maximise recovery.
- Sorting gold, silver and palladium from old circuit boards in e-waste facilities, then sending them for refining and reuse.
- Sorting plastic types for higher purity in recycled plastic.

Electric vehicle batteries are his clearest example of the stakes: lithium, cobalt and nickel recovered from an old pack is material that does not need to be mined.

## What do the numbers say?

He cites three figures. Industries using AI in disassembly report a 30% increase in the retrieval of usable components. Companies implementing these technologies report up to a 50% improvement in material recovery rates. And in one case study, AI-driven robots disassembling electronic devices raised material recovery by 40%, with the recovered metals sold back to manufacturers in a closed loop. A second case study, an AI-guided disassembly system for automotive parts at a manufacturing company, cut time and cost and produced refurbished parts for new vehicles.

The companies and studies behind these figures are not named, so read them as the direction of travel rather than benchmarks you can reproduce. Anyone wanting to build such a system will need to go to the robotics literature for the how.

## Who should watch

Engineers curious about where ML meets physical manufacturing, sustainability teams looking for a quick framing of AI-assisted disassembly, and product designers, since the 80% design-stage figure puts much of the responsibility on them. If you want model architectures or robot control details, this is not that talk. Lav Kumar gave a version of it at [Conf42 Platform Engineering 2024](https://www.conf42.com/Platform_Engineering_2024_Lav_Kumar_revolutionizing_sustainability_economy) too.

## Related Conf42 talks

- Neel Shah on [green and sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Clifton Reddy on [green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.
- Sanjeev Pellikoduku on [cloud, AI and sustainability](https://www.conf42.com/Golang_2025_Sanjeev_Pellikoduku_cloud_ai_sustainability) at Conf42 Golang 2025.

[Watch Lav Kumar's talk](https://www.conf42.com/Machine_Learning_2024_Lav_Kumar_revolutionizing_sustainability_circular)

[Watch the talk on YouTube](https://youtu.be/_xL-j9jPpQY).

## Watch the talk

[Revolutionizing Sustainability: AI-Driven Disassembly for a Circular Economy](https://www.conf42.com/Machine_Learning_2024_Lav_Kumar_revolutionizing_sustainability_circular) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
