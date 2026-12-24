# Stop tossing webhooks at ServiceNow - an observable ITSM framework

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/observable-itsm-honeycomb-servicenow-integration

In short: Matt Morris (RapDev.io) at Conf42 Cloud Native 2023 on rich two-way observability-ITSM integrations, shown with Honeycomb and ServiceNow

The standard integration between an observability tool and an ITSM tool is a webhook that turns an alert into a ticket, which is DevOps' old toss-it-over-the-wall problem wearing a new badge. At Conf42 Cloud Native 2023, Matt Morris, Principal Solutions Engineer at RapDev.io, proposed what these integrations should do instead, a checklist he calls the Observable ITSM Framework, and demoed his own Honeycomb-to-ServiceNow integration doing most of it.

He anticipates the eye-roll at the word ITSM in his first minute. The talk earns the patience.

## Why did ITSM and observability drift apart?

Morris's backstory: Dev and Ops merged into DevOps, SRE gave it practices, workloads moved from on-prem to lift-and-shift cloud to cloud native, and monoliths became microservices. Each shift weakened a pillar of classic ITSM. Change management is no longer the toll gate before production when CI/CD ships many times a day. The CMDB's value rests on an accurate inventory, and keeping one current for ephemeral cloud resources is near impossible and hard to justify. Service maps drawn the traditional way don't fit anymore, and leadership loses the big picture.

His point is that the observability side already has the data to fix all of that; nobody is using it.

## What's wrong with today's integrations?

They are built to check a box rather than to drive outcomes. A webhook plus a little host data strips out the context, and responders end up switching between tools to work out what an incident means, where it came from and who is affected. "Observability is about context rich data. Don't listen to those people who try to tell you it's about three pillars," Matt Morris said at Conf42 Cloud Native 2023. Meanwhile the ITSM team stays on an island, its processes seen as red tape, and both tools leave value on the table.

## What should the integration do?

His framework, version 1.0, groups the requirements:

- **Changes and deploys.** Create change records automatically from CI/CD and show them as markers in the observability tool. Attach an SLO to a change request, and if it burns after the change, back it out. Open a change in the observability tool to see its effect on real users.
- **Service components and maps.** Create CMDB records for every entity and SLO the observability tool sees, from telemetry, auto-refreshed so they never go stale. Build maps from host attributes and parent-child relationships in traces. Setup in five minutes or less.
- **Incidents.** Create rich incidents, directly or via event management, with the affected services, entities and SLOs, plus responsible team and severity set from the alert payload by the teams who write the alerts.
- **Troubleshooting.** One click from any detected incident back to the exact view in the observability tool, and one click from a user-reported incident too.

## What does the demo show?

Setup: import an update set from his repo into ServiceNow, add a Honeycomb API key, choose whether to populate the CMDB. That is the whole install. Behind the scenes it registers alert recipients in Honeycomb and imports observed entities into the CMDB.

Then four scenes. A new microservice demo service appears in ServiceNow with a service map drawn entirely from Honeycomb telemetry, down to Kubernetes pods and nodes. An SLO burn alert, routed to an assignment group named in the alert itself, lights up the frontend node on the map, and an Open in Honeycomb button jumps straight to the affected SLO. A change request for the cart service's caching, once moved to Implement, links to a live Honeycomb query of transaction counts and a duration heatmap two hours either side of the change, scoped to the cart service. And a user-reported incident that only says the demo app is slow still gets a one-click route into Honeycomb, where a latency spike from earlier in the night shows up when you zoom out to the last 8 hours.

The user-reported case is the one most integrations skip, and it is the one that wins over service desks.

## Who should watch

SREs whose company runs ServiceNow and who are tired of tickets with no context, and ITSM leads wondering why engineers route around their processes. Expect one vendor pairing in the demo; the framework itself is tool-agnostic.

## Related Conf42 talks

- Fred Moyer on [SLOs and error budgets at scale](https://www.conf42.com/Observability_2023_Fred_Moyer_slos_error_budgets_scale) at Conf42 Observability 2023.
- Ricardo Castro on [alerting on SLOs and error budget policies](https://www.conf42.com/Site_Reliability_Engineering_2022_Ricardo_Castro_alerting_slos_error_budget_policies).
- Shelby Spees on [cutting infrastructure spend on Honeycomb's highest-volume service with Graviton2](https://www.conf42.com/Cloud_Native_2021_Shelby_Spees_graviton2_honeycomb_infra_spend_highestvolume_service).

[Watch Matt Morris's talk](https://www.conf42.com/Cloud_Native_2023_Matt_Morris_nextgen_enterprise_workflows_observability)

[Watch the talk on YouTube](https://youtu.be/Kk3fdtgj1No).

## Watch the talk

[Next-generation Enterprise Workflows: Unlock Observability at Scale](https://www.conf42.com/Cloud_Native_2023_Matt_Morris_nextgen_enterprise_workflows_observability) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
