# The numbers behind cloud-powered open banking, in ten minutes

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/devops2025/cloud-open-banking-engagement-and-security

In short: Narendra Bhargav Boggarapu of Wells Fargo at Conf42 DevOps 2025 on how cloud platforms and APIs drive open banking engagement, access and security.

Open banking is mostly an API problem with a trust problem attached. At Conf42 DevOps 2025, [Narendra Bhargav Boggarapu](https://www.conf42.com/DevOps_2025_Narendra_Bhargav_Boggarapu_cloud_banking_security), Lead Software Engineer at Wells Fargo, gave a brief, statistics-heavy overview of how cloud platforms are reshaping open banking, from customer engagement to security and regulation.

Be clear on what this is: a short executive-style briefing of only a few minutes. It's built around industry figures rather than architecture, and it doesn't name the sources for those figures, so treat them as the speaker's summary rather than benchmarks to quote in your next design review.

## The headline claims

Boggarapu opens with adoption. He says 87 percent of financial institutions are implementing or planning open banking initiatives, and he credits the shift with a 71 percent increase in customer engagement and a 43 percent drop in customer acquisition costs. The talk title leans on the engagement number, so this is the claim to weigh most carefully.

The cloud's role, in his telling, is plumbing at scale. He describes 2 billion monthly API calls handled securely between banks and third parties, and links that to better customer satisfaction and wider access to financial products for underserved populations. Further figures cover personal financial management tool adoption, financial literacy and competition among providers.

## Security and consent are the product

For a DevOps audience the more useful thread is what has to be true for any of this to work. He emphasises robust encryption of customer data, transparent consent protocols that customers actually understand, and compliance with regulation such as PSD2, which he calls non-negotiable. Trust, in this framing, is a feature you ship and measure, not a disclaimer at the bottom of a page.

He also names three persistent challenges and how they are handled: data privacy, through advanced encryption and strict access controls; integration with legacy core systems, through middleware; and keeping up with evolving global regulatory standards, through frameworks that are continuously updated. That legacy-integration point is where most of the real engineering lives, and anyone who has wrapped a mainframe in a REST API will nod along.

## Success stories and what's next

He cites a few anonymised examples: a fintech startup growing through lending products built on open banking APIs, a traditional bank growing its senior customer base with user-friendly tools, and a major bank lifting engagement with an AI-powered financial advisor. Looking ahead, he expects AI and blockchain to add predictive analytics and transaction transparency, and pushes for global standardisation of APIs to make cross-border financial services easier.

## Who should watch

Engineers new to fintech who want the business context for why their bank keeps shipping APIs, and product people who need a quick framing of open banking's promises. Engineers looking for API gateway designs, consent flows or PSD2 implementation details will want a more technical session alongside it.

## Related Conf42 talks

- [Srinivas Allam on modernising iSeries banking systems with Go](https://www.conf42.com/Golang_2025_Srinivas_Allam_banking_modernization_fintech) at Conf42 Golang 2025
- [Ashish Dibouliya of Webster Bank on AI data governance for compliance in modern banking](https://www.conf42.com/Kube_Native_2025_Ashish_Dibouliya_banking_compliance_governance) at Conf42 Kube Native 2025
- [Raghunadha Dornala on ensemble load balancing for cloud banking transactions](https://www.conf42.com/DevSecOps_2025_Raghunadha_Dornala_banking_load_cloud) at Conf42 DevSecOps 2025

[Watch Narendra Bhargav Boggarapu's talk](https://www.conf42.com/DevOps_2025_Narendra_Bhargav_Boggarapu_cloud_banking_security)

[Watch the talk on YouTube](https://youtu.be/RiDmwGI_Z8Q).

## Watch the talk

[Cloud-Powered Open Banking: Revolutionizing Financial Services with 71% Higher Consumer Engagement and Enhanced Security](https://www.conf42.com/DevOps_2025_Narendra_Bhargav_Boggarapu_cloud_banking_security) at Conf42 DevOps 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
