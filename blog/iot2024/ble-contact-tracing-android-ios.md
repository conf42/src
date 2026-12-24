# Contact tracing over BLE, and the iOS background quirk that shaped it

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/ble-contact-tracing-android-ios

In short: Parth Menon (Meta) at Conf42 IoT 2024 on a BLE contact tracing app built at SAP Labs India that worked around Android and iOS GATT limits for 7,000+ staff

The hard part of Bluetooth contact tracing isn't the epidemiology, it's that Android and iOS each break a different half of the protocol. At Conf42 Internet of Things (IoT) 2024, Parth Menon, who leads Mobile Storage Infra on Android for Meta's products, told the story of the COVID-era contact tracing app he helped build in the R&D department at SAP Labs India, and the cross-platform Bluetooth Low Energy (BLE) architecture that got around both operating systems' limits.

It's a short talk, under ten minutes, and one of the more concretely technical sessions of the event: a real problem, real platform constraints and the design that resolved them, with 7,000+ employees as the outcome.

## What problem did SAP need solved?

During 2020 and early 2021, as offices reopened, SAP tracked visitors on a manual sign-up sheet. When someone reported sick, staff went through the sheet and phoned everyone who might have been in contact. It took a couple of days, during which the infection could keep spreading, and it was full of false positives: people on opposite sides of the campus landed on the same sheet.

The business wanted automation, less delay and, since COVID looked temporary, minimal hardware spend. The answer was the device everyone already carried and nobody shares at the office: their phone.

## Why Bluetooth Low Energy?

BLE uses little power, has a short range (a feature for contact tracing) and can move small amounts of data. Both Android and iOS support the Generic Attribute Profile (GATT): a device advertises a service ID in its scan record, nearby scanners find it, connect, and read a scan response or characteristic that identifies the device or user.

The team also ruled out the alternatives. Wi-Fi drained the battery more and was more complicated, especially on iOS. RFID meant hardware investment. NFC's range was too low. Classic Bluetooth now broadcasts temporary MAC addresses, precisely so malls and advertisers can't track people, which also made it useless for identifying colleagues.

## Where do Android and iOS each fall short?

This is the meat of the talk. On Android, multiple clients can connect to one server, but when a client connects to a second server the first connection drops, and connections are asynchronous, so you have to queue them yourself and risk missing nearby devices. On the plus side, Android can broadcast two IDs in the scan record and its scan response keeps working with the app backgrounded or the screen locked.

iOS is the mirror image. Its scanner API queues connections for you, but it can broadcast only a single ID per service. "When the app is backgrounded, the scan response will return a null value, making it impossible to identify the device," Parth Menon said at Conf42 IoT 2024.

## Three tracing paths, one contact graph

Every phone reports who it saw to SAP's internal servers at regular intervals, building a graph of employee contacts. The architecture runs three independent methods:

- **Android to Android**: the advertiser broadcasts two IDs, one for the service and one for the user; the scanner records the second as an edge.
- **iOS to iOS**: every device advertises the same service ID, scanners pick up the temporary MAC address of each GATT server, connect, and read a characteristic holding the device identifier.
- **Cross-platform**: every Android device also runs a GATT server, and the iOS device does the work, connecting and reading the Android ID, and reporting the edge in both directions.

Putting the iOS phone in charge of mixed pairs sidesteps both problems at once: the null background scan response on iOS and the queueing limits of Android GATT clients. It's a nice example of designing around the platform instead of fighting it.

## Did it work, and what about privacy?

More than 7,000 employees installed the app and used it to visit the office. Geofencing kept it from running in the background when employees weren't at work, so it wasn't tracking people's private lives. SAP holds a patent on the approach.

## Who should watch

Mobile engineers who have fought BLE background behaviour, IoT developers designing proximity features across Android and iOS, and anyone who likes a talk where the constraint table explains the architecture.

## Related Conf42 talks

- Matteo Crippa on [mobile telemetry](https://www.conf42.com/Internet_of_Things_IoT_2024_Matteo_Crippa_mobile_telemetry) at Conf42 IoT 2024.
- Radu Vunvulea on [COVID-19 as a catalyst for cloud security](https://www.conf42.com/Python_2022_Radu_Vunvulea_covid19_cloud_security_catalyst) at Conf42 Python 2022.
- Jaspreet Kumar on [mobile app reliability](https://www.conf42.com/Chaos_Engineering_2025_Jaspreet_Kumar_mobile_apps) at Conf42 Chaos Engineering 2025.

[Watch Parth Menon's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Parth_Menon_crisis_management)

[Watch the talk on YouTube](https://youtu.be/_49I2NJk5NA).

## Watch the talk

[Building Solutions for Crisis Management: The Contact Tracing Journey at SAP Labs](https://www.conf42.com/Internet_of_Things_IoT_2024_Parth_Menon_crisis_management) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
