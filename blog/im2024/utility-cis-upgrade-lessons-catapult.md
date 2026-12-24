# The billing system is the heart of a utility, so replace it carefully

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/im2024/utility-cis-upgrade-lessons-catapult

In short: Rajesh Kolli (ykunt inc) at Conf42 Incident Management 2024 on modernising a utility's customer information system, with Kansas City BPU's Catapult project

When a utility's billing system misbehaves, thousands of households find out on the same day. At Conf42 Incident Management 2024, Rajesh Kolli (ykunt inc) walked through why utilities replace their legacy customer information systems (CIS), what a modern one has to connect to, and how the Board of Public Utilities in Kansas City ran its Catapult project, which moved head-end, meter data management, CIS and asset management systems off legacy software in one programme.

One note on scope: the abstract promises an AI-driven case study and efficiency forecasts, but the talk itself is mainly about CIS modernisation. AI and analytics show up as things a modern platform makes possible (demand forecasting, predictive maintenance), not as models the speaker built. Watch it for how a utility's core systems fit together.

## What does a CIS actually do?

The CIS is the system that runs customer interactions, billing and services, and it centralises customer data so the rest of the utility can work from one source. In a modern setup, smart meters feed usage data through meter data management into billing with no human in the loop. "So everything is automated from the grid to the billing system," Rajesh Kolli said at Conf42 Incident Management 2024. Customers, meanwhile, expect to check usage, see their bill and pay from their phones.

He also explains a constraint most software engineers never think about: US public utilities answer to regulators who approve their rate structures, so any change that adds a financial burden on customers goes through a formal process, and the CIS has to implement whatever rate structure is approved.

## Why do legacy systems hold utilities back?

His list of legacy problems is familiar from any old enterprise platform: scalability limits as data and customer base grow, siloed systems without real-time communication, inefficient workflows (he describes ten clicks to reach the information needed to answer a customer), rising maintenance costs, and security weaknesses against modern threats. Many still run on-premises with in-house server, admin and DevOps staff handling every installation and upgrade, and long response times during high-demand periods hurt customer satisfaction.

## The CIS sits in the middle of everything

The architectural point is integration. A modern CIS connects to meter data management (MDM), which collects and processes the meter readings first, to GIS and CRM, and to asset management such as IBM Maximo for meters, inventory and crews during outages. Smart meters and IoT devices generate enough data that some checks, such as meter voltage tests, no longer need a technician sent out from the depot.

Real-time analytics on top of that data supports peak demand management. His example is a big NFL game when everyone is home at once; with forecasting from smart device data, a utility can reward customers for using less energy during peak times. The same platform handles net metering, where customers with their own solar panels feed surplus into the grid and draw from it when they need more.

## How do you replace it without a blackout in billing?

The upgrade process he describes is deliberately unglamorous:

- **Assessment**: evaluate weaknesses and bottlenecks, collect pain points from end users, find regulatory and compliance gaps.
- **Planning**: a technology roadmap, resource allocation, and goals aligned with the board's strategic priorities.
- **Implementation**: phased, functionality moved over piece by piece before the final cutover, with data migration planned so nothing is lost or corrupted.
- **Training and support**: billing clerks, MDM analysts and business users trained, with regression test cases run before go-live.
- **Risk mitigation**: a separate team identifying risks and their operational impact during the transition.

## What changed after Catapult?

The outcomes he reports are mostly qualitative: reduced processing times through automated workflows, faster query resolution with customer data at hand, data-driven demand forecasting, cost savings from modern infrastructure, better collaboration between departments and faster onboarding. The one number he gives is billing: issues from the daily billing cycles dropped by more than 50 to 60 percent with the new system, which he credits to data availability, accuracy and dashboards.

Looking ahead, he expects the modern CIS to absorb EV charging stations, more renewable sources and new regulations through incremental upgrades rather than another big-bang replacement.

## Who should watch

Engineers and IT leaders in utilities or other regulated industries planning a core-system replacement, and anyone curious how meter data actually becomes a bill. Those looking for AI architecture should pick a different talk.

## Related Conf42 talks

- Rajkumar Chindanuru on [legacy modernisation strategies](https://www.conf42.com/Golang_2025_Rajkumar_Chindanuru_legacy_modernization_strategies) at Conf42 Golang 2025.
- Harika Chebrolu on [AI helping the energy industry's smart, green transition](https://www.conf42.com/Machine_Learning_2022_Harika_Chebrolu_ai_help_energy_Industry_accelerate_smart_green_transition) at Conf42 Machine Learning 2022.
- Richard Lees and Jorge Alvarez on [monolith to microservice modernisation](https://www.conf42.com/Cloud_Native_2024_Richard_Lees_Jorge_Alvarez_monolith_microservice_modernization) at Conf42 Cloud Native 2024.

[Watch Rajesh Kolli's talk](https://www.conf42.com/Incident_Management_2024_Rajesh_Kolli_36_ai_utility_operations)

[Watch the talk on YouTube](https://youtu.be/CkVXjsTZeA0).

## Watch the talk

[AI-Driven Innovations in Utility Operations: Enhancing Incident Management and Operational Efficiency](https://www.conf42.com/Incident_Management_2024_Rajesh_Kolli_36_ai_utility_operations) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
