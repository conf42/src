# Five internal AI projects at Aviatrix, from sales briefs to Copilot

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/aviatrix-five-internal-ai-projects

In short: Tabraiz Feham (Aviatrix) at Conf42 Machine Learning 2024 on five in-house AI projects, the tool stack behind each and the numbers reported

Most enterprise AI talks are about strategy. This one is a show-and-tell. At Conf42 Machine Learning 2024, Tabraiz Feham, who works on SaaS product development at Aviatrix, walked through five AI projects the multi-cloud networking company runs internally: customer briefs for sales, lead scoring, a support chatbot, GitHub Copilot and AI-generated presentations, each with its tool stack and the results the team reports.

The talk is short, roughly ten minutes, and it's an inventory rather than a teardown: no architecture diagrams, no prompts, no evaluation method behind the percentages. What it does give you is a realistic picture of where a mid-size B2B company actually put AI first: sales, support and developer productivity, with off-the-shelf tools glued together rather than models trained in house.

For context, Aviatrix sells networking and security across AWS, Azure, GCP and Alibaba Cloud and, in his words, is "Trusted by over 500 enterprises worldwide."

## What does a sales team get from AI first?

Two of the five projects point at sales.

**Network mission briefs** pull real-time customer insights from several sources into one 360-degree view of each customer, so a salesperson walks into a call knowing the account. The stack: Coda for document generation, Copy.ai for the AI-written narrative, and a data lake for storage. The team has generated over 500 briefs and reports a 30% shorter sales cycle, data access twice as fast and 95% accuracy in insights.

**The lead scoring app** matches leads against the ideal customer profile (ICP), pulls data from various sources automatically and assigns a score from multiple factors, so the team works the most promising prospects first. It runs on Copy.ai for content, Coda for workflow automation and Salesforce as the CRM, scores over 5,000 leads a month, and is credited with a 25% lift in lead conversion and a 15% boost in sales productivity.

Both are the same pattern: gather scattered customer data, let a model write the summary or the score, put it where sales already works.

## Can a chatbot really cut support tickets in half?

That's the claim. The AI support chatbot answers common questions on the Aviatrix support portal on its own and escalates the hard ones, creating tickets in Zendesk and routing them to the right support tier. Intercom handles the live chat and Copy.ai the content. Reported results: 80% of common inquiries automated, response time down 60%, support tickets down 50%. The escalation path is the part worth copying; a support bot that can't hand off is just a polite wall.

## What did GitHub Copilot do for the developers?

Aviatrix rolled out GitHub Copilot in Visual Studio Code, tied into the CI/CD pipeline. The numbers here are the most eye-catching and the least explained: development speed up 50%, developer productivity up 40%, and 30,000 lines of code contributed. Lines of code as a success metric will make some engineers twitch, and the talk doesn't say how speed or productivity were measured, so read these as the team's own estimates.

## And the slide decks?

The fifth project is an AI presentation platform that builds slides automatically, keeps them on brand and helps with visual storytelling. The team reports a 70% reduction in presentation preparation time, twice the engagement and 30% more content personalisation. Given how many hours a sales org spends nudging boxes on slides, this one may have the shortest payback of the lot.

## Who should watch

Ops, sales engineering and IT leads looking for a concrete list of where to start with AI inside a company, and a sense of which off-the-shelf tools tend to show up in the stack. If you want to know how to build any of these, the talk won't tell you; if you need a slide of plausible first projects for your own leadership, it's ten well-spent minutes.

## Related Conf42 talks

- Pramod Nammi on [AI product management for enterprises](https://www.conf42.com/Machine_Learning_2024_Pramod_Nammi_unleashing_innovation_mastering) at Conf42 Machine Learning 2024.
- Abhi Ram Reddy Salammagari on [enhancing incident chatbots](https://www.conf42.com/Incident_Management_2024_Abhi_Ram_Reddy_Salammagari_1_enhancing_incident_chatbots) at Conf42 Incident Management 2024.
- Zain Hasan on [building chatbots with retrieval-augmented generation](https://www.conf42.com/Large_Language_Models_LLMs_2024_Zain_Hasan_chatbots_retrievalaugmented_building) at Conf42 LLMs 2024.

[Watch Tabraiz Feham's talk](https://www.conf42.com/Machine_Learning_2024_Tabraiz_Feham_enterprise_implementation_stack)

[Watch the talk on YouTube](https://youtu.be/ZrL09g2-BjA).

## Watch the talk

[Enterprise AI Implementation - Tech Stack, Use-cases and Success](https://www.conf42.com/Machine_Learning_2024_Tabraiz_Feham_enterprise_implementation_stack) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
