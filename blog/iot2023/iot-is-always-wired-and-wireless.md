# Every real IoT system is wired and wireless at once

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/iot-is-always-wired-and-wireless

In short: Samarth Gupta (Think Future Technologies) at Conf42 IoT 2023 on picking IoT protocols, from UART and I2C to Zigbee, LoRaWAN and NB-IoT

The wired-versus-wireless debate in IoT has a boring answer, and Samarth Gupta, IoT Developer at Think Future Technologies, gives it at Conf42 IoT 2023: a complex IoT system always uses both. Sensors talk to the microcontroller over wires, the microcontroller talks to the gateway and the server over radio, and your job is to pick the right protocol for each hop based on power, range and how much data you actually send.

The talk is a guided tour of about a dozen protocols, with the trade-offs of each and a few opinions along the way. It is an introduction, and a good one if you came to IoT from the server side and the acronyms on a datasheet still look like line noise.

## Wired: reliable, secure, a bit dull

Gupta sells the wired side honestly. A cable gives a known path from point A to point B, so less interference, no eavesdropping from outside the enclosure, and better speed. He points out that Ethernet still beats Wi-Fi at home: on his 1 Gbps connection, Wi-Fi gets 400 to 600 Mbps while the cable gets the full gigabit.

Then the basics every embedded developer meets on day one:

- **UART**: the simplest serial protocol, in almost every appliance from smart TVs to cars, easy to implement and short-range.
- **I2C**: two wires, many devices, each with its own address. Most industrial-grade sensors sit on an I2C bus. Fewer devices on the bus buys you more range or speed.
- **SPI**: one master (usually the microcontroller), high speed, but four wires per slave, so the wiring grows fast. You find it in anything with an antenna, Wi-Fi routers included.

The industrial and automotive layer comes next. **Modbus** runs most manufacturing machinery. **OPC UA**, a standard from a consortium of IoT vendors, exists so a Samsung gateway can talk to a Siemens or Honeywell sensor; it is complex to implement, but SDKs hide most of that. **CAN** carries engine RPM, coolant temperature, speed and fuel level in every vehicle, and you can read part of it by plugging a reader into the OBD port.

His verdict on the wired world is that not much innovation happens there. Which is where the second half of the talk comes in. Samarth Gupta said at Conf42 IoT 2023: "wireless protocols are much more interesting than wired ones because wired ones is something very basic".

## Wireless: pick two of range, power and speed

Bluetooth is short range, roughly 20 to 25 metres, and BLE trades range for battery life, which suits a smartwatch that only needs two or three metres. Wi-Fi gives high data rates but draws too much power for battery devices, so it lives in things on mains power, like smart speakers.

**Zigbee** is the home-automation workhorse: low power, a gateway, mesh networking where devices relay each other's messages, and a range of about 100 metres. He has an opinion on the rivalry with Z-Wave too: "According to me, I think in the war between Zigbee and Zwave, Zigbee has already won that war".

## LoRaWAN, NB-IoT and a satellite twist

His favourite is **LoRaWAN**: a cheap gateway in your home gives you a private network over 5 to 8 km, and battery-powered sensors can run five to eight years. The price is speed, often a few kbps, which is plenty for a temperature reading. It runs on the unlicensed ISM band and shows up in smart cities and smart agriculture.

**NB-IoT** does a similar job on licensed spectrum, sold by mobile operators who reuse their existing 4G and 5G antennas. Gupta has used both, and his deciding factor is ownership: LoRaWAN lets you run your own infrastructure, NB-IoT means going through a network provider. **Sigfox**, in the same low-power wide-area space, he describes as slowly getting outdated.

The fun bit is Lacuna, a startup putting LoRaWAN receivers on satellites so that anything with a view of the sky, say a container ship, can send sensor data to your server.

## How to choose

His method is short. Start from the use case. Does the device have mains power, a battery or solar? How much data does it send? Temperature and humidity values fit a low-power wide-area protocol; a video stream needs Wi-Fi or Ethernet. A smart LED shows the mix in one product: wired from the microcontroller to the LED, Wi-Fi or Zigbee from the microcontroller to the internet. A smart factory runs its machines on Modbus and its environment sensors on LoRaWAN.

## Who should watch

Software engineers starting on hardware, product people who need to read an IoT architecture diagram, and anyone choosing between LoRaWAN and NB-IoT for a battery-powered fleet. Seasoned embedded engineers will know most of it.

## Related Conf42 talks

- Ketul Dusane on [IoT messaging latency and throughput](https://www.conf42.com/Internet_of_Things_IoT_2025_Ketul_Dusane_messaging_latency_throughput) at Conf42 IoT 2025.
- Abdul Hameed Mohammed on [IoT connectivity across industries](https://www.conf42.com/DevOps_2025_Abdul_Hameed_Mohammed_iot_connectivity_industries) at Conf42 DevOps 2025.
- Sai Charan Madugula on [networking for IoT and 5G](https://www.conf42.com/Cloud_Native_2025_Sai_Charan_Madugula_networking_iot_5g) at Conf42 Cloud Native 2025.

[Watch Samarth Gupta's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Samarth_Gupta_communication_protocols)

[Watch the talk on YouTube](https://youtu.be/Chikclfi0tU).

## Watch the talk

[Communication Protocols for IoT Systems](https://www.conf42.com/Internet_of_Things_IoT_2023_Samarth_Gupta_communication_protocols) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
