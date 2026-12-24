# In the year of efficiency, SRE beats another dashboard

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/sre-as-an-answer-to-layoffs

In short: Fabio Alves (FIAP) at Conf42 SRE 2023 on why SRE and well-defined SLOs, not dashboards, are the way to save money in a year of layoffs and budget cuts

Spring 2023 was the year of efficiency: budgets reviewed, hiring frozen, layoffs announced by the tens of thousands. Fabio Alves, MBA Professor at FIAP and a technology executive, used his [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Fabio_Alves_improve_efficiency_crises_time) to argue that the structural answer to that pressure is investing in SRE, with SLOs at its core, rather than cutting people or buying another reporting tool.

It is a business case talk, aimed more at the people who sign budgets than at the people who hold the pager.

## From digital transformation to digital efficiency

Alves starts with a timeline. Virtualization, the mother of cloud computing, ended the era of buying a server before starting a project. Waterfall gave way to agile, agile brought DevOps and the end of the silo between development and operations, then came mobile and the iPhone. Covid-19 accelerated everything: a hot market, quiet quitting, developers holding two or three jobs at once, and a wave of Web 3.0, metaverse and NFT talk.

Then the bubble burst. Recession in many countries, inflation, budget cuts, and the layoff figures he puts on screen: about 27,000 positions at Amazon, 10,000 at Microsoft, 10% of the workforce at Salesforce, around 13% at Meta, 19,000 at Accenture. ChatGPT arrived at the same time and made everyone feel pressured to be more effective. He calls this the age of digital efficiency.

His motivation is personal. At a large company he worked at a few months earlier, he was responsible for a savings strategy, and the expectation was that adopting Power Platform and dashboards would make developers more efficient. He disagreed, and left. "I believe that you should do something more structural," Alves said at Conf42 SRE 2023.

## What is the business case?

His list of reasons is a chain: more reliable systems mean fewer incidents, faster resolution keeps products available, and SRE and DevOps together raise agility. Collaboration between ops and dev builds trust and, he argues, lowers pressure on teams afraid for their jobs. The financial side is reduced downtime costs, better resource allocation (time moves from fixing bugs to building features), better scalability and lower maintenance costs.

He makes a specific point about consulting firms. When clients cut technology spend, consultancies feel it first, and when buyers pay the same money either way, a firm that ships with SRE practice (lower MTTR, better security, more reliable architecture) stands out.

He quotes adoption results for Google, LinkedIn, Netflix and Dropbox, such as a 50% lower incident rate at Google and 90% fewer outages at Dropbox. He gives no sources for these, so treat them as illustrations rather than benchmarks.

## Where are most companies on SRE maturity?

From a state of SRE survey he cites, 6% of organizations are immature, 32% emerging and 42% maturing, which he reads as 80% of the market still having savings available from adopting SRE alongside DevOps. On where SREs spend their week, reducing MTTR leads at around 67-70%, followed by building and maintaining automation code at 60%, and security and running experiments to reduce production failure risk at over 50%.

## Why SLOs are the main event

The same data shows 75% of respondents use SLOs to evaluate service levels, and Alves calls the SLO the heart of SRE, because it produces the error budget that makes experimenting, and occasionally being wrong, safe. The difficulty is data: too many sources, too many metrics, monitoring tools that don't make the SLO easy to get. He suggests SLO families for business and end-user views (availability, engagement, satisfaction, conversion), for performance (utilization, response time, traffic, saturation, success rate) and for mobile apps (adoption, availability, response time, crashes and the app store rating). Targets come mostly from end-user experience (26%), historical data and industry standards (24%) and current system behaviour (20%).

He ends on AIOps, which he expects generative AI to accelerate, and FinOps to stop unnecessary cloud spend.

## Who should watch

Engineering managers who need language to defend reliability work during a budget review. Practising SREs will find the SLO material familiar and the business framing useful.

## Related Conf42 talks

- Muhammad Jihad on [starting an SLO implementation](https://www.conf42.com/Site_Reliability_Engineering_2023_Muhammad_Jihad_starting_slos_implementation) at Conf42 SRE 2023.
- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale).
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies).

[Watch the talk on YouTube](https://youtu.be/qp8K-ZS7E5U).

## Watch the talk

[Why SRE is the best way to improve efficiency in crises time like these?](https://www.conf42.com/Site_Reliability_Engineering_2023_Fabio_Alves_improve_efficiency_crises_time) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
