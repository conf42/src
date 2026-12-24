# ML in the data center, from failure prediction to PUE

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/ml-driven-data-center-operations-results

In short: At Conf42 Python 2025, Ashok Jonnalagadda of Hilmar reports results from ML-driven data center ops across maintenance, cooling, security and capacity.

Ashok Jonnalagadda, Principal Infrastructure Engineer at Hilmar, gave a short, number-dense talk at Conf42 Python 2025 on applying machine learning to data center operations. His headline figures: a 47% cut in unexpected equipment failures from predictive maintenance and a 31% improvement in resource utilisation from dynamic, workload-aware allocation.

Set expectations first. This is a rapid slide summary of about ten minutes, with no code, no model architecture beyond names, and no methodology for how the numbers were measured. It is useful as a map of where ML pays off in a facility, less so as a how-to.

## Predictive maintenance: warnings measured in days

The first area is equipment failure. ML models read real-time sensor data on temperature, vibration and power patterns and raise alerts up to 72 hours before a likely problem. Ashok cites 96% prediction accuracy and an average of 127 hours of downtime prevented per quarter.

The pattern is familiar from any reliability work: the value isn't the model, it is the lead time it buys the people who swap the fan.

## Utilisation and latency come from smarter placement

On compute, the system allocates resources dynamically from real-time workload analysis. Beyond the 31% utilisation gain, he reports server latency down 38% through intelligent load balancing and predictive traffic management, and application response 42% faster.

## Cooling is where the money is

Energy management gets the biggest numbers. A deep learning model tuned cooling through real-time temperature optimisation and airflow management, which he credits with a 42% improvement in cooling efficiency and 3.2 million kWh saved a year across the facilities. AI-driven thermal mapping and load distribution took power usage effectiveness from roughly 1.6 to 1.7 down to below 1.25 within six months.

If you have ever watched a CRAC unit fight a hot aisle it can't see, this section will feel very plausible.

## Security and capacity planning

For security, he describes threat detection at 98.5% accuracy across more than a million security events per second, a false-positive rate he puts below 0.01%, and critical incidents handled within 45 seconds.

Capacity planning uses LSTM neural networks over historical data across 2,000 performance metrics to forecast demand up to 18 months ahead, with scaling triggered 72 hours before predicted spikes. Across these programmes he cites average annual savings of $2.4 million for enterprise-scale deployments.

## The honest part: data quality and MLOps

The integration section is brief but worth noting. The hard parts are the ones every ML team knows: validation and cleansing pipelines so training data is consistent and labelled, balancing training cost against model complexity, and continuous integration plus monitoring so models keep behaving in production.

Two case studies close it out: a regional cloud provider's 800 kW facility saving 35% on energy with AI cooling, and a Fortune 500 deployment above six megawatts cutting equipment failures by 40% with predictive maintenance.

## Who should watch

Infrastructure and facilities engineers who need a quick inventory of ML use cases to pitch internally will get value in ten minutes. If you want to build one of these systems, you'll need to look elsewhere for the details.

## Related Conf42 talks

- [Ashok Jonnalagadda: AI in the Machine Room: How Smart Algorithms Transformed Our Data Center Operations](https://www.conf42.com/DevOps_2025_Ashok_Jonnalagadda_ai_datacenter_operations), his talk on the same theme for a DevOps audience.
- [Vamsi Gadireddy: Accelerating Cloud Datacenter Buildouts: Strategies for Faster Deployment](https://www.conf42.com/Kube_Native_2025_Vamsi_Gadireddy_datacenter_deployment_acceleration), the step before you operate a facility.
- [Veda Swaroop Meduri: AI-Powered Predictive Analytics for Multi-Cloud Management](https://www.conf42.com/Cloud_Native_2025_Veda_Swaroop_Meduri_predictive_analytics_management), the same forecasting ideas one layer up.

[Watch Ashok Jonnalagadda's talk](https://www.conf42.com/Python_2025_Ashok_Jonnalagadda_ai_datacenters_operations)

[Watch the talk on YouTube](https://youtu.be/A1_hTbee4KU).

## Watch the talk

[AI in Data Centers: Achieving 47% Failure Reduction and 31% Efficiency Gains Through ML-Driven Operations](https://www.conf42.com/Python_2025_Ashok_Jonnalagadda_ai_datacenters_operations) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
