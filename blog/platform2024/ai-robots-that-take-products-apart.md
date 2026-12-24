# Teaching robots to take products apart for the circular economy

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/ai-robots-that-take-products-apart

In short: Lav Kumar (Salesforce) at Conf42 Platform Engineering 2024 on AI-guided robotic disassembly to recover metals and cut e-waste

Shredding a phone is the fastest way to recycle it and the worst way to get its gold back. At Conf42 Platform Engineering 2024, Lav Kumar, Lead Member of Technical Staff at Salesforce, makes the case for the opposite approach: AI that works out how a product was put together, and robots that take it apart precisely enough to recover what is inside.

It is a sustainability talk on a platform engineering stage, so expect manufacturing and materials rather than Kubernetes. Kumar gave a version of it at Conf42 Machine Learning 2024 too.

## Why is disassembly the bottleneck?

Because modern products are dense. Kumar points out that "a single smartphone contains over 60 different elements," Lav Kumar said at Conf42 Platform Engineering 2024, including gold, silver and rare earths, all packed tightly with plastics and other metals. Laptops, batteries and cars follow the same pattern. At end of life that density means valuable components get discarded, which is both an economic loss and more waste.

He also cites research that "up to 80 percent of a product's environment impact is determined at the stage of design." Good design helps, but whatever is already in circulation still has to be taken apart efficiently to be reclaimed.

## What do AI and robots actually do here?

Two jobs. The AI analyses a product's structure and material composition, identifies the screws, fasteners and adhesives, and decides the order in which components should come off so nothing valuable is missed or contaminated. The robots execute that plan, with sensors that tell them what material they are holding so they can adjust grip or cutting technique rather than crush a circuit board.

Traditional recycling, by contrast, often shreds first and sorts later, which mixes metals and plastics and lowers the value of everything recovered. Glued-together products make it worse.

## What are the numbers?

Kumar quotes several figures from industry adopters, without naming the companies:

- a 30% increase in usable components retrieved by firms using AI-driven disassembly;
- up to a 50% improvement in material recovery rates;
- a 40% increase in recovered valuable materials in one e-waste case, where robots with vision systems and machine learning pulled out processors, memory chips and batteries for resale to manufacturers;
- recycled aluminium saving up to 95% of the energy needed to make new aluminium from bauxite.

A second case covers electric vehicle batteries, where an AI-guided system separated lithium, cobalt and nickel with minimal contamination, pure enough to go back into new batteries. That closed loop is the circular economy in one sentence. AI also helps sorting downstream, separating plastics by chemical composition so the recycled material is clean enough for automotive or construction use.

## What comes next?

He expects AI to analyse material composition in real time during disassembly, which matters most in electronics where designs change fast, and new robotic tools to handle products that are currently too complex or labour-intensive to recycle at all.

## Who should watch

Engineers curious about where AI meets physical-world sustainability, and anyone building software for manufacturing or recycling operations. It is a conceptual overview with industry statistics rather than an implementation walkthrough, and the figures are presented without their original sources.

## Related Conf42 talks

- Lav Kumar's earlier version, [AI-driven disassembly for a circular economy](https://www.conf42.com/Machine_Learning_2024_Lav_Kumar_revolutionizing_sustainability_circular), at Conf42 Machine Learning 2024.
- Neel Shah on [green, sustainable software](https://www.conf42.com/DevOps_2024_Neel_Shah_green_sustainable_software) at Conf42 DevOps 2024.
- Clifton Reddy on [green code](https://www.conf42.com/DevSecOps_2024_Clifton_Reddy_green_code_sustainable) at Conf42 DevSecOps 2024.

[Watch Lav Kumar's talk](https://www.conf42.com/Platform_Engineering_2024_Lav_Kumar_revolutionizing_sustainability_economy)

[Watch the talk on YouTube](https://youtu.be/zW-SXHxCgXk).

## Watch the talk

[AI Disassembly for a Sustainable Circular Economy](https://www.conf42.com/Platform_Engineering_2024_Lav_Kumar_revolutionizing_sustainability_economy) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
