# Personalised offers start with integrated systems, not better copy

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/eai-turns-silos-into-personal-offers

In short: Vamsi Srivangipuram (DIRECTV) at Conf42 Platform Engineering 2024 on how enterprise application integration feeds offer management

The salesperson calls a hot lead, only to learn the customer bought last week. Vamsi Srivangipuram, Principal Software Engineer at DIRECTV, has been that salesperson, and at Conf42 Platform Engineering 2024 he uses moments like that to make the case for enterprise application integration (EAI) as the foundation of offer management. The takeaway: personalised offers fail on stale, siloed data long before they fail on creative.

Srivangipuram brings 18 years across solution design, business analysis and product management, the last ten at DIRECTV driving solutions in the offers and decisioning space. This is a business-architecture talk, aimed at the people who have to explain to leadership why integration is worth funding.

## When does a business need to care?

He starts with a startup: an accounting program, a CRM, an email tool, none of them talking. Marketing wants a prospect list, so someone walks over to sales, who exports it from the CRM by hand. Fine at ten people. As the company scales it adds HR, a CMS, billing, analytics, supply chain, messaging, and customers start expecting the website, the app and the store to know who they are. He cites Accenture: 91% of consumers prefer brands that recognise them and provide relevant offers. "customer loyalty isn't just granted. It must be earned," Vamsi Srivangipuram said at Conf42 Platform Engineering 2024.

Without integration, he argues, every team works from outdated or conflicting data. Manual segmentation goes stale before the campaign launches. McKinsey's estimate, on his slides, is that companies lose 20-30% of revenue to poor integration.

## What is EAI, in his words?

The textbook definition is the connection and coordination of software applications across an organisation. His shorter one: "it addresses lack of communication." He walks through four integration types:

- **Presentation integration**: merging apps at the UI level, sometimes screen scraping. Unified view, but outdated and shallow.
- **Business process integration**: an order in order management triggers the invoice and books the installation technician. Efficient, but each touchpoint is a security surface and a failure can ripple system-wide.
- **Data integration**: transforming data so other systems can interpret it. Raises quality, and spreads bad data just as fast if nobody maintains it.
- **Communication integration**: APIs, microservices and middleware. Flexible, scalable and asynchronous, at the cost of complexity and exposed APIs to secure.

On methodology he goes from point-to-point (does not scale), through hub-and-spoke, bus and middleware (logic abstracted so a vendor can be swapped later), to microservices, which he calls the most widely used today.

## Does it pay off?

His case studies: Sephora joined in-store and app data so staff can recognise a customer who browsed a product on the app, and consolidated its regional affiliate programmes; his slides credit the loyalty integration with a 27% increase in conversion and an 11% rise in average order value. Shell unified loyalty programmes across regions so pricing analysts can tell whether a station's customers are passing through or live nearby. He also quotes Epsilon's 29% lift in open rates for personalised emails and McKinsey's figure of up to 50% lower acquisition costs.

The implementation roadmap is four phases: planning, modelling, implementation and maintenance, with the last one covering monitoring and feeding changing business needs back in. Best practices are clear objectives, planning with every stakeholder from legal to sales, standards so vendors stay swappable, data quality as a daily job, and agile delivery.

## Who should watch

Engineers and architects in retail, telecom or any business with a loyalty programme and a dozen systems that do not talk to each other. Expect frameworks and industry statistics, not code.

## Related Conf42 talks

- Prakash Vanga on [enterprise integration management](https://www.conf42.com/Machine_Learning_2025_Prakash_Vanga_integration_enterprise_management) at Conf42 Machine Learning 2025.
- Sudhakar Guduri on [data integration mastery](https://www.conf42.com/Machine_Learning_2025_Sudhakar_Guduri_data_integration_mastery).
- Hubert Dulay on [the streaming plane](https://www.conf42.com/Platform_Engineering_2024_Hubert_Dulay_streaming_plane) at the same event.

[Watch Vamsi Srivangipuram's talk](https://www.conf42.com/Platform_Engineering_2024_Vamsi_Srivangipuram_management_integration_datadriven)

[Watch the talk on YouTube](https://youtu.be/SVsdcUDziwI).

## Watch the talk

[Optimizing Offer Management Through Enterprise Application Integration (EAI): A Data-Driven Approach](https://www.conf42.com/Platform_Engineering_2024_Vamsi_Srivangipuram_management_integration_datadriven) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
