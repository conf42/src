# Telemetry beats logging when your BLE device is at the bottom of a pool

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/ble-telemetry-beats-logging

In short: Matteo Crippa (Intent) at Conf42 Internet of Things (IoT) 2024 on using the phone as a telemetry proxy to debug BLE devices from the office

Your logs only contain what you remembered to log, and the user is halfway up a mountain. Matteo Crippa, mobile team lead at Intent, a company that builds companion apps for connected devices, argued at Conf42 Internet of Things (IoT) 2024 that automated telemetry, captured by the phone as it talks to a Bluetooth Low Energy peripheral, turns days of field debugging into hours at your desk.

Crippa has been building iOS apps since the first public iOS SDK beta, more than 15 years, and since 2019 a lot of Flutter companion apps for IoT products. The talk ends with a pitch for his team's help, but the core is a practical argument any mobile or firmware engineer can use.

## Why isn't logging enough?

"Automation is the key," he says, and that is the whole difference. Logging depends on a developer deciding in advance where to put log lines. Miss one condition and you find out when the device is in the field, and if the app is being used to climb a mountain, swim or drive a fast car, shipping a debug build and asking the user to repeat the climb isn't an option.

Telemetry, in his framing, is an automated, continuous stream of data that lets you replay what happened second by second. It behaves like a transparent proxy: it captures everything, stores it locally on the phone when there is no connection, and syncs to a back end once there is.

## A drone makes the case

His warm-up example is a hobby of his: building custom drones. Motors, propellers, antenna, GPS and battery all have to work together, or the drone ends up splashed on the floor. Open-source flight firmware exposes the data, but you can't plug in a cable mid-flight. Telemetry gives you motor speeds, battery temperature and millivolts, GPS position and the camera feed in real time, which answers whether you can make it home before the battery dies and where to look if you don't.

## What goes into a BLE telemetry timeline

Devices with their own connectivity (Wi-Fi, NB-IoT, a SIM) can send telemetry directly. BLE devices can't, so either a physical gateway or the phone has to relay. For the phone-as-gateway case, his list of what to capture:

- connection status and RSSI (signal strength)
- battery levels, for every battery the peripheral has
- the full flow of commands sent and received
- BLE error codes
- the firmware version

Put on one timeline, that is close to a replay of the session.

## Telemetry in action: the swimming pool

The scenario is a BLE tracker used in a pool, with a trainer on the side waiting for a swimmer to finish a lap, and a complaint that training data is missing. Behavioural debugging tells you only that. Logs show a battery update at 55% and then a peripheral disconnect, which is interesting and not much more. Telemetry shows the GATT notification, firmware 0.2, the battery dropping suddenly to 5% after a specific command, then the disconnect. The sync is intermittent because the battery collapses, which points at the firmware, not the app.

"the developer doesn't have to start swimming or learn swimming," Matteo Crippa said at Conf42 Internet of Things (IoT) 2024. The bug was found in hours from the office, and the same data could be shared with the QA and firmware teams to reproduce it.

## How it fits into an app

The tool he describes is built on the native layers, Objective-C on iOS and a low-level implementation on Android, so Flutter and React Native apps can import it without trouble. Data is stored locally, synced when there is internet, and browsable remotely by developers, QA and firmware engineers alike. His advice is to collect almost everything and filter later.

His business case is three lines: shorter time to market, lower debugging and testing costs, and more reliable products with fewer returns. If you doubt it, he suggests reading the app store reviews of BLE apps that launched without that groundwork.

## Who should watch

Mobile developers building companion apps, firmware engineers tired of irreproducible field bugs, and QA teams testing connected products outdoors.

## Related Conf42 talks

- Samarth Gupta (Think Future Technologies) on [communication protocols for IoT systems](https://www.conf42.com/Internet_of_Things_IoT_2023_Samarth_Gupta_communication_protocols) at Conf42 Internet of Things (IoT) 2023.
- Vipin Jain (Metacube Software) on [an end-to-end testing strategy for IoT systems](https://www.conf42.com/Internet_of_Things_IoT_2023_Vipin_Jain_endtoend_testing_strategy).
- Sai Krishna Paladugu (FedEx) on [iOS-powered contactless kiosks](https://www.conf42.com/Internet_of_Things_IoT_2024_Sai_Krishna_Paladugu_kiosk_ios).

[Watch Matteo Crippa's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Matteo_Crippa_mobile_telemetry)

[Watch the talk on YouTube](https://youtu.be/rViaR9NaYFw).

## Watch the talk

[Unveiling the Vital Link between IoT and Mobile: The Power of Telemetry](https://www.conf42.com/Internet_of_Things_IoT_2024_Matteo_Crippa_mobile_telemetry) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
