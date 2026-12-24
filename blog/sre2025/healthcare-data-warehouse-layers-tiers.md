# Healthcare data warehouses run on layers, partitions and tiers

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/healthcare-data-warehouse-layers-tiers

In short: Vishal Jaiswal of Optum at Conf42 SRE 2025 on the layered architecture, partitioning and hot/warm/cold storage behind predictive analytics in hospitals.

A hospital produces two kinds of data: rows that fit a star schema and everything else, and the everything else is winning. At Conf42 Site Reliability Engineering (SRE) 2025, Vishal Jaiswal, Senior Manager Technology at Optum with around two decades in IT, walked through how to build a predictive analytics data warehouse for hospitals that stays fast and available while that unstructured share keeps growing.

This is an architecture talk with a healthcare accent, aimed at people who own ETL, data models and query performance rather than pagers. The SRE angle is availability and performance at scale for data that clinicians depend on.

## Three layers, each with a job

Jaiswal frames the warehouse as a multi-layer architecture:

- **Ingestion,** which has to take both real-time streams from patient monitoring systems and batch loads of administrative records.
- **Storage,** split between structured and unstructured data.
- **Analytics,** where stream processing, batch ETL and machine learning pipelines run.

The structured side leans on dimensional modelling, with star schemas for the transactional data and the goal of sub-second responses for most queries. The unstructured side, clinical narratives and documents, goes into document stores with flexible JSON schemas. The design detail that ties them together is reference pointers between structured and unstructured records, so a query can join a patient encounter to its clinical notes without forcing both into one shape.

## Partition by time, because most questions are about time

The performance section is the most transferable. Jaiswal notes that time-series analysis queries make up a large share of healthcare analytical workloads, so partitioning strategy matters more than almost anything else. He describes machine-learning-driven partition scheme selection, custom healthcare-specific indexing patterns based on how data is actually searched, column storage optimisation, compression, and intelligent query routing and caching in front of BI tools.

None of that is unique to healthcare. What makes it pressing there is the mix: thousands of concurrent query sessions from clinical and administrative departments, years of history kept for trend analysis, and peak loads that follow admission and discharge cycles.

## Hot, warm, cold, by clinical urgency

The storage tiering slide is the clearest. Hot data lives in memory for mission-critical patient information: real-time monitoring, active treatment protocols, emergency clinical decisions. Warm data sits on SSD and covers roughly the last 30 to 90 days of clinical history and upcoming appointments. Cold data goes to secure cloud archives with compliance-certified encryption and tamper-proof audit trails for regulatory records.

Tiering by clinical urgency rather than just access frequency is a nice touch. The cost of a slow query on an ICU dashboard is not the same as on last year's billing report.

## Challenges and the roadmap

He closes with the hard parts: EHR and legacy system integration, security and compliance, and unstructured data volume. The roadmap is assessment and planning, architecture design, pilot implementation, then full deployment and training, with stakeholder involvement throughout and security built into the foundation rather than added later.

The talk is heavy with percentage improvements credited to recent studies and healthcare organisations, without naming them. Use them as a sense of direction rather than as Optum's own metrics.

## Who should watch

Data engineers and architects building analytics platforms in healthcare or another regulated, document-heavy domain. SREs supporting a warehouse team will get useful vocabulary for the tiering and partitioning conversations. If you want code or a specific vendor stack, the talk stays at the architecture level.

## Related Conf42 talks

- [Cloud-Native Data Engineering in Healthcare: Powering Precision Medicine](https://www.conf42.com/Cloud_Native_2025_Santhosh_Kumar_Rai_data_engineering_healthcare_precision) by Santhosh Kumar Rai covers the pipeline side for clinical data.
- [LLM-Audited EHR Pipelines](https://www.conf42.com/Kube_Native_2025_Manikesh_Iruku_ehr_pipelines_accuracy) by Manikesh Iruku looks at keeping EHR data accurate as it flows in.
- [Enterprise Data Warehouses for Nonprofits](https://www.conf42.com/Python_2025_Rao_Marapatla_data_warehouses_nonprofits) by Rao Marapatla shows the same warehouse thinking on a much smaller budget.

[Watch Vishal Jaiswal's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vishal_Jaiswal_building_scalable_resilient)

[Watch the talk on YouTube](https://youtu.be/Xe2Yc-CH2Js).

## Watch the talk

[Building Scalable, Resilient Predictive Analytics Data Warehouses in Healthcare: SRE Focus](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Vishal_Jaiswal_building_scalable_resilient) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
