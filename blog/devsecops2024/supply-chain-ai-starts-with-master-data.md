# Supply chain AI is only as good as your master data

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/devsecops2024/supply-chain-ai-starts-with-master-data

In short: Madhusudan S Vadigicherla (Integra Lifesciences) at Conf42 DevSecOps 2024 on AI for demand sensing, supplier risk and inventory in supply chains

A regulated product can only be made from an approved supplier's material, so when that supplier stumbles, so does your whole supply chain. At Conf42 DevSecOps 2024, Madhusudan S Vadigicherla, Director of Supply Chain Systems at Integra Lifesciences, walks through where AI makes supply chains more resilient, from short-term demand sensing to supplier network stabilisation, and keeps coming back to the unglamorous prerequisite: clean master data.

This is a supply chain systems talk with 19 years of practitioner experience behind it, not a software supply chain security talk. The security content is a section on fraud detection and cyber threats; the bulk is planning, ERP and logistics.

## Why are supply chains so hard to plan?

Madhusudan lists four pressures, with figures from his slides:

- **Data deluge:** the global datasphere was expected to hit 175 zettabytes by 2025, with supply chains contributing 25% of that growth. Forecasting needs item, location, time and point-of-sale data together.
- **System complexity:** a typical supply chain runs 15 to 20 interconnected systems, from the core ERP (inventory, procurement, order management) through demand and supply planning to picking, packing, conveyor and transport systems in logistics.
- **Demand pressure:** customers expect same-day, next-day or four-hour delivery, with less time to react.
- **COVID-19 aftershocks:** plant closures and shortages showed that shipment history alone can't drive a forecast. He puts the cost of disruption at $184 million per organisation.

## Where does AI help first?

Data movement is his most concrete example. In a classic ERP setup, pulling data from one system into another took four to six hours, processing took another four to six, hundreds of batch jobs ran overnight, and business users got the system the next morning. Moved to the cloud, with targeted refreshes and microservices, the same work finishes in under an hour. That's less an AI story than a modernisation one, and he presents it as the foundation the AI sits on.

From there he covers predictive insights: spotting anomalies (a sale last month and the same month last year doesn't guarantee one next year), planning safety stock, deciding which customer to fulfil first and which distribution centre should hold which product.

## The use cases worth knowing

- **Demand sensing:** short-term forecasting, a week to three months, for volatile and intermittent SKUs where long-range tools struggle. Organisations spend millions to gain a point or two of forecast accuracy, he notes.
- **Cost prediction:** freight and raw material prices swing with supply and demand; AI turns those inputs into cost predictions for planning and budgeting.
- **Supplier network stabilisation:** his own life sciences example. Regulation ties a product to approved suppliers, which concentrates risk; AI-assisted assessment helps find dual-sourcing options that still meet compliance.
- **Fraud detection and compliance:** a supplier certified for one material must stay that way, or an FDA audit can shut the business.
- **Data and compliance management:** listed last, stressed most.

On that final point, Madhusudan said at Conf42 DevSecOps 2024, "It is all about garbage in garbage out." If master data is wrong, every safety stock calculation and forecast built on it is wrong too.

## What are the claimed gains?

The figures he cites: forecast accuracy improved by up to 60%, inventory costs down 20 to 30% through demand sensing, excess inventory reduced by 20 to 30%, carrying costs down 18%, order fulfilment accuracy up to 95%, and 73% of professionals reporting faster, more accurate decisions. The talk doesn't say where each figure comes from, so read them as the case for investing rather than a benchmark. He also touches on capacity planning, modelling resources, equipment and material together to avoid bottlenecks, and on robotic picking and packing in warehouses.

## Who should watch

Engineers and architects joining a supply chain or ERP team who want a practitioner's map of where AI fits, and DevSecOps people supporting those systems who need the business context. If you came for SBOMs and dependency attacks, see the related talks below instead.

## Related Conf42 talks

- Madhusudan S Vadigicherla on [supply chain forecasting](https://www.conf42.com/Golang_2025_Madhusudan_S_Vadigicherla_supply_chain_forecasting) at Conf42 Golang 2025.
- Vishnu Prasad on [supply chain reliability in warehouses](https://www.conf42.com/DevOps_2026_Vishnu_Prasad_supplychain_reliability_warehouses) at Conf42 DevOps 2026.
- Danish Tariq and Hassan Khan Yusufzai on [npm supply chain attacks](https://www.conf42.com/DevSecOps_2023_Danish_Tariq_Hassan_Khan_Yusufzai_supply_chain_npm_attacks), for the software side, at Conf42 DevSecOps 2023.

[Watch Madhusudan S Vadigicherla's talk](https://www.conf42.com/DevSecOps_2024_Madhusudan_S_Vadigicherla_ai_supply_chains)

[Watch the talk on YouTube](https://youtu.be/2UP_KHnKfbs).

## Watch the talk

[Leveraging AI for Resilient Supply Chains: Navigating Complexity and Disruptions with DevSecOps](https://www.conf42.com/DevSecOps_2024_Madhusudan_S_Vadigicherla_ai_supply_chains) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
