# Azure Load Testing, from portal click to CI/CD gate

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/azure-load-testing-jmeter-locust-pipelines

In short: Peter De Tender of Microsoft at Conf42 SRE 2025 demos Azure Load Testing with URL tests, JMeter and Locust scripts, and runs from CI/CD pipelines or REST.

Load testing is the part of SRE where you get to break things on purpose and call it diligence. At Conf42 SRE 2025, Peter De Tender, an Azure technical trainer at Microsoft, gave a demo-heavy tour of Azure Load Testing: build a test in the portal, see the JMeter script it generates, swap in Locust, then trigger the whole thing from a pipeline.

This is a vendor talk about a Microsoft managed service, and Peter says so cheerfully. It's also one of the more practical half hours on the topic, because most of it is a live portal session with real knobs.

## Hammer the staging environment, not production

Peter's framing of SRE is blunt: a large chunk of the job is stress testing, because making a workload highly available means knowing how it behaves under real load. Load, in his definition, can be users, sessions or raw traffic, as with a streaming service where bandwidth matters more than headcount.

Azure Load Testing is a managed service, so nothing to install. It can target anything reachable over HTTP or HTTPS: an App Service, a VM, an API endpoint, and not only workloads hosted in Azure. His advice is to aim it at test, acceptance or staging, since you don't want your experiment to become the incident.

## The portal writes your JMeter file for you

The first demo is the URL-based test. Peter adds a GET request against his own blog's homepage, shows how to add sub-paths and other HTTP methods, query parameters and headers, and chains a second request to another endpoint to simulate a flow.

A few details worth knowing:

- **Secrets and certificates** come from Key Vault, and the test needs a managed identity with role-based access to read them.
- **Each engine instance handles up to 250 users**, so simulating 1,000 users means four instances. The portal's display of this confused even Peter for a moment.
- **Load patterns** can be linear, step or spike. His example of a spike: a food-ordering platform at breakfast and lunch.
- **Test criteria** let you fail a run on a metric such as response time, and Application Insights adds server-side metrics.

The neat reveal: even though he started from the URL form, the service converted everything into a JMeter test plan behind the scenes. Download it, and you have the config, the JSON and the JMX XML ready to version and upload as a script-based test.

## JMeter or Locust, same dashboard

Azure Load Testing began on Apache JMeter and later added Locust. The difference, per Peter, is mostly how you write the test: JMeter uses JMX files, Locust uses Python. His Locust script pulls a to-do item and checks for a 200 response. Running it and reading the results look identical in the portal, so you can standardise on whichever framework your team already uses elsewhere.

## Then take the human out of it

The SRE point is automation. In Azure DevOps you install the Azure Load Testing extension from the Visual Studio Marketplace and add a stage that points at the load test resource, resource group and YAML config. In GitHub Actions, the equivalent is the azure/load-testing action. Neither is required: since it's just another Azure service, you can authenticate, get a token and trigger runs with plain REST calls and curl.

His live Azure DevOps run failed on permissions, which is the most realistic pipeline demo you'll see this year.

He closes by pointing to Azure Chaos Studio as the companion service for chaos experiments on Azure workloads.

## Who should watch

Teams on Azure that run load tests by hand today, and anyone who wants to see how a managed load-testing service maps onto JMeter and Locust. If you're on another cloud, the pipeline ideas transfer; the clicks don't.

## Related Conf42 talks

- [Load testing with F1](https://www.conf42.com/Golang_2022_Adelina_Simion_Andy_Kuszyk_load_testing_f1) by Adelina Simion and Andy Kuszyk, the open-source Go route.
- [Chaos engineering at Microsoft with Azure Chaos Studio](https://www.conf42.com/Chaos_Engineering_2022_John_EngelKemnetz_azure_chaos_studio), the service Peter mentions at the end.
- [Peter De Tender on deploying Azure end-to-end scenarios while sleeping](https://www.conf42.com/AI_Agents_2026_Peter_De_Tender_azure_deployment_automation), more of his automation habits.

[Watch Peter De Tender's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Peter_De_Tender_azure_load_testing) from [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/R4diTt1i2go).

## Watch the talk

[Azure Load Testing in action](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Peter_De_Tender_azure_load_testing) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
