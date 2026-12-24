# Health monitoring that keeps working when the grid is gone

Conf42 Blog, 2026-12-01. https://www.conf42.com/blog/sre2025/ble-health-monitors-for-disaster-zones

In short: Bhushan Gopala Reddy of Aruba Networks at Conf42 SRE 2025 on BLE health monitors for disaster zones, with mesh links, power budgets and error budgets.

Hospital monitoring equipment assumes stable power and a network, which are the first two things an earthquake takes away. At Conf42 Site Reliability Engineering 2025, Bhushan Gopala Reddy, an Embedded Software Engineer at Aruba Networks, presented research on Bluetooth Low Energy health monitors built for disaster zones, and on applying SRE ideas such as error budgets and graceful degradation to devices strapped to patients.

The target in the abstract is 99.99% uptime, in conditions with no grid, no internet, dust, debris and temperature extremes. Consumer fitness trackers can be wrong now and then. A device tracking heart rate, SpO2, temperature and respiration in a field hospital cannot.

## Make the radio link heal itself

The first set of techniques is about BLE connection resilience. Dynamic device discovery rebuilds connections automatically as patients are moved. Multi-path communication keeps a signal alive when the primary route fails, which Bhushan reports raised connection reliability from 92.4% to 99.7% in field testing. Devices keep transmitting core vitals at signal levels as low as -95 dBm.

The key design choice is that devices form a mesh and relay each other's data. A self-healing network routes around damaged or disconnected nodes, so one dead device does not create a monitoring blind spot.

## Power is the real SLO

Batteries decide how long the system lasts, so a lot of the talk is a power budget:

- **Adaptive sampling** by patient criticality and remaining charge; stable patients are sampled less often, cutting their power draw by 62.4%.
- **Edge processing** to analyse locally instead of transmitting raw data, taking idle current from 4.2 mA to 0.8 mA.
- **Coordinated transmission windows** across devices, a 28.3% overall power reduction against a standard BLE implementation.
- **Energy harvesting** from kinetic, thermal and ambient RF sources, extending operation by 18 to 26% in favourable conditions.

Sampling a stable patient less often to save battery for an unstable one is triage, applied to firmware.

## Firmware updates over a straw

Over-the-air updates in a disaster zone have to survive tiny bandwidth and dropped links. The team ships delta updates instead of full images, shrinking typical payloads from tens of kilobytes to around 8 to 12 KB, plus aggressive compression. Checkpointing lets an interrupted update resume where it stopped, and an automatic rollback reverts to the last stable version when an integrity check fails. Field testing showed a 92.2% first-attempt success rate.

## Error budgets per function

The SRE section is the most transferable. Instead of one reliability number, the system sets different targets per function: the strictest for critical alert delivery, a high one for the overall system, and a looser 98.5% for non-critical features so the team can still iterate on them. Healthcare-specific SLIs follow: vitals latency under one second, alert delivery under 200 ms, data accuracy at 99.5%, and battery-life prediction within plus or minus 5%.

When resources run short, graceful degradation sheds non-essential features first, scales data resolution with patient status, keeps local alerting running with no central system, and lets nearby devices take over monitoring for a failing unit.

Bhushan reports deployments after the Nepal earthquake and Hurricane Maria, including monitoring over 5,000 patients across 15 field hospitals at 99.3% uptime.

## Who should watch

Embedded and IoT engineers working on devices that must work offline, and SREs curious how error budgets and SLIs translate to hardware in hostile places. Some figures in the talk move quickly, so treat it as a tour of techniques, each worth looking up on its own.

## Related Conf42 talks

- [Bhushan Gopala Reddy on self-healing IoT microservices in Go](https://www.conf42.com/Golang_2025_Bhushan_Gopala_Reddy_iot_microservices_resilience) at Conf42 Golang 2025, the backend side of the same resilience problem.
- [Ramakrishna Ambati on predictive maintenance for medical diagnostic devices at the IoT edge](https://www.conf42.com/Internet_of_Things_IoT_2025_Ramakrishna_Ambati_maintenance_predictive_medical) at Conf42 IoT 2025.

[Watch Bhushan Gopala Reddy's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Bhushan_Gopala_Reddy_resilient_health_monitoring), part of [Conf42 SRE 2025](https://www.conf42.com/sre2025).

[Watch the talk on YouTube](https://youtu.be/9liSpntNqNc).

## Watch the talk

[Resilient Health Monitoring: Engineering BLE Systems for Disaster Zone Reliability](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Bhushan_Gopala_Reddy_resilient_health_monitoring) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
