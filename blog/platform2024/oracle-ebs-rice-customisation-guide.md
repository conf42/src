# Customise Oracle EBS the supported way or redo it after every patch

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/oracle-ebs-rice-customisation-guide

In short: Harikrishna Reddy (Medical College of Wisconsin) at Conf42 Platform Engineering 2024 on customising Oracle EBS with reports, interfaces, conversions, extensions

Every company that buys Oracle E-Business Suite ends up bending it to fit, and the bending has a name: RICE. At Conf42 Platform Engineering 2024, Harikrishna Reddy, Senior Enterprise Applications Engineer at the Medical College of Wisconsin, gives a practical survey of the four RICE components (reports, interfaces, conversions and extensions) and the one rule that ties them together: customise inside Oracle's guidelines, or your work disappears at the next patch.

One note before you press play: the talk is entirely about Oracle EBS. The abstract's mention of Microsoft Fabric doesn't come up, so come for the ERP content.

## What is RICE, and why should a platform engineer care?

RICE stands for Reports, Interfaces, Conversions and Extensions, the framework for customising Oracle EBS. Reddy's framing for this audience is that the modular approach lets a platform team adapt a large ERP to changing business demands without forking it, and slot it into a platform-centric architecture. His slides cite that 78% of Oracle EBS users implement RICE customisations within two years of deployment.

## Reports: standard, custom, ad hoc

Standard reports ship with whichever EBS modules you license. Custom reports exist because every company has its own requirements. Ad hoc reports cover real-time analysis. When designing them, think about data sources, formatting and what the users actually need.

On tooling, his slides put Oracle Report Builder at 45% usage, BI Publisher at 35% and Oracle Business Intelligence Enterprise Edition at 20%. His own recommendation in the talk is BI Publisher, with OBIEE rarely used.

## Interfaces: where the security questions live

Interfaces connect EBS to everything else, and come in three shapes: API-based (web services and REST), file-based, and messaging through queues or topics. The design checklist is data formats, security and error handling. He stresses security because an interface is literally someone getting into your system, or you getting into theirs, often across firewalls. Oracle Integration Cloud and Oracle SOA Suite are the integration tools he sees in use.

## Conversions: the data is the system

Conversions cover migration, transformation and loading, for data migration, warehousing and archiving. Plan for data quality, formatting and validation, and use Oracle's loaders such as Data Pump and SQL*Loader, typically when a legacy application is shut down and its data moves into Oracle. The slides add the steps that save projects: cleansing and validation, mapping source to target structures, testing conversion scripts, and mock conversions.

His reasoning for taking it seriously is blunt: a system is its data, and corrupted data damages everything that runs on top of it.

## Extensions: the patch cycle is the real constraint

Extensions are where companies add custom tables, custom forms, and custom workflows, such as an approval chain with three levels at one company and fifteen at another. Build them with Oracle's own tools like Oracle Application Extension or JDeveloper, and follow Oracle's customisation guidelines strictly.

The reason is the upgrade cycle. Oracle patches twice a year, and "if you don't follow the correct process, aligned by Oracle, all your changes, the custom changes will be wiped out," Harikrishna Reddy said at Conf42 Platform Engineering 2024. You then rebuild them by hand.

## Do the case studies hold up?

He closes with case-study figures: a manufacturing company saving $75 million through improved reporting, a retail chain saving $12 million through supply chain interfaces, a financial institution reaching 99.98% data accuracy after migration, and a pharmaceutical company saving $15 million through extensions. He describes them as gathered from a small survey and online sources, with no companies named, so treat them as illustrations rather than benchmarks.

The best practices are the durable part: a clear strategy, iterative development and testing including mock conversions, balancing customisation against maintainability and future upgrades, and the Oracle community at support.oracle.com.

## Who should watch

Engineers who have just landed on an Oracle EBS team and need the vocabulary, or platform engineers who suddenly own an ERP integration. It is an overview, without code or demos.

## Related Conf42 talks

- Krishna Anumula on [Oracle migrations to AWS](https://www.conf42.com/Machine_Learning_2025_Krishna_Anumula_oracle_migrations_aws).
- Sravan Kumar Nendrambaka on [SAP enterprise optimisation](https://www.conf42.com/Cloud_Native_2025_Sravan_Kumar_Nendrambaka_sap_enterprise_optimization).
- Narendra Chennupati on [migrating legacy integrations](https://www.conf42.com/Machine_Learning_2025_Narendra_Chennupati_migration_legacy_integration).

[Watch Harikrishna Reddy's talk](https://www.conf42.com/Platform_Engineering_2024_Harikrishna_Reddy_oracle_rice_optimization)

[Watch the talk on YouTube](https://youtu.be/xWBHu-1Zcb0).

## Watch the talk

[Unveiling Oracle RICE: A Comprehensive Guide to Optimizing Reports, Interfaces, Conversions, and Extensions](https://www.conf42.com/Platform_Engineering_2024_Harikrishna_Reddy_oracle_rice_optimization) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
