# Hyperautomation puts RPA, ML and process mining on the SAP MRP run

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/hyperautomation-for-sap-production-planning

In short: Karthiksai Chenna (Rich Products) at Conf42 DevSecOps 2024 on hyperautomation in SAP production planning with RPA, AI, ML and process mining

In most factories the MRP run and the maintenance schedule are still where people spend their time copying data and stopping the line. At Conf42 DevSecOps 2024, Karthiksai Chenna of Rich Products, a senior SAP delivery lead with 15 years in supply chain digitalisation, makes the case for hyperautomation in SAP Production Planning (SAP PP): combining robotic process automation, AI, machine learning and process mining so planning runs with far less manual work and far fewer surprises.

It's a short, figure-heavy overview pitched at manufacturing and SAP people, with one anonymised case study. There's no SAP configuration or code on screen.

## What is hyperautomation, exactly?

His definition opens the talk: "Hyperautomation is more than just process automation." It layers four technologies, each with its own job and the figure he attaches to it:

- **RPA** handles repetitive, rule-based work such as data entry and order processing, up to 70% faster, with far fewer human errors.
- **AI** turns production data into predictive insight, forecasting demand with up to 95% accuracy.
- **ML** adapts production schedules as requirements change, improving efficiency by around 20%.
- **Process mining** finds the bottlenecks in workflows, cutting production cycle times by up to 15%.

For scale he cites Gartner's prediction of an $860 billion market for hyperautomation-enabling software by 2025, followed by his own aside: "860 billion is too much."

## Why forecasting sits at the centre

Karthiksai keeps returning to forecasting, because in manufacturing that's where demand comes from. Sales produces the forecast and hands the demand to manufacturing leads, who pass it to the floor. Better forecasts ripple down: his figures are forecast accuracy up 15 to 40%, inventory down 15 to 25%, lead times cut by 25 to 40% and resource utilisation up 20 to 30%. With IoT devices and analytics watching the line, he cites downtime falling by 25 to 45% and detection and response times halving.

## Where does it touch SAP PP directly?

The material requirements planning run. MRP works out how much material each finished good needs so you don't run short mid-production, and he describes RPA automating MRP runs, reducing manual data handling by 70% and errors by 90%. AI takes over the maintenance calendar. Today, plants on eight- or twelve-hour shifts schedule maintenance windows, stop the line, and review the downtime in their TPM meetings afterwards; predictive maintenance aims to schedule it before anything fails. ML adds adaptive scheduling and anomaly detection, and process mining feeds continuous improvement.

## The automotive case study

A leading automotive manufacturer, unnamed, struggled with a complex production ecosystem, resource management and on-time delivery. It used RPA to automate scheduling, AI for predictive maintenance with 90% accuracy in predicting equipment failures, ML to optimise schedules from historical data, and process mining to find workflow inefficiencies, cutting unplanned downtime by 35%. The outcome he reports is a streamlined plan, better resource management and higher on-time delivery.

## What's holding it back?

Two things come up when he talks to steering committees and manufacturing VPs. Integration first: you're joining software to machines, usually through a manufacturing execution system (MES), and that's where projects get hard. Then data privacy: production lines carry customer, vendor and financial data, and he cites 31% of executives worried about sensitive production and customer data.

Looking ahead, he places hyperautomation at the core of Industry 4.0, with a projected 18.7% CAGR to $26.5 billion by 2026, and mentions his own company's move towards an IoT-controlled smart factory.

## Who should watch

SAP PP consultants, manufacturing IT leads and supply chain engineers who need a quick, numbers-first briefing for a hyperautomation business case. Anyone looking for DevSecOps tooling or implementation detail won't find it here; the security content is the integration and privacy discussion.

## Related Conf42 talks

- Madhusudan S Vadigicherla on [AI for resilient supply chains](https://www.conf42.com/DevSecOps_2024_Madhusudan_S_Vadigicherla_ai_supply_chains), from the same event.
- Uday Bheemarpu on [RPA ecosystems](https://www.conf42.com/Platform_Engineering_2025_Uday_Bheemarpu_salesforce_rpa_ecosystems) at Conf42 Platform Engineering 2025.
- Venkateswaran Petchiappan on [orchestrating SAP pipelines](https://www.conf42.com/Platform_Engineering_2025_Venkateswaran_Petchiappan_orchestrating_sap_pipelines) at Conf42 Platform Engineering 2025.

[Watch Karthiksai Chenna's talk](https://www.conf42.com/DevSecOps_2024_Karthiksai_Chenna_hyperautomation_sap_operations)

[Watch the talk on YouTube](https://youtu.be/W8auOXSDuAs).

## Watch the talk

[Revolutionizing SAP Production Planning with Hyperautomation: Secure, Efficient, and Insight-Driven Operations](https://www.conf42.com/DevSecOps_2024_Karthiksai_Chenna_hyperautomation_sap_operations) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
