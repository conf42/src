# Your fitness band's BLE encryption ends at the phone's Bluetooth stack

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/web2022/ble-encryption-ends-at-the-phone

In short: Meghana Rao and Ananya M Gowda (Deep Armor) at Conf42 Web 3.0 2022 on how any Bluetooth-permitted app can read a wearable's decrypted data

Bluetooth Low Energy encrypts the link between your fitness band and your phone, and that is exactly where the protection stops. At Conf42 Web 3.0 2022, Meghana Rao and Ananya M Gowda, security analysts at Deep Armor, show a malware app on an ordinary Android phone reading step counts and calories off a paired Xiaomi Mi Band 2, in real time, without breaking any crypto at all.

The lesson is about trust boundaries, not radio hacking: the wearable trusts the whole phone, and every app on it.

## Why are wearables hard to secure?

Ananya opens with the shape of an IoT ecosystem: nodes with sensors, gateways, a smartphone and a cloud backend, all talking different protocols. Fitness trackers are the case study, because people wear them all day and they collect geolocation, biometric data, sensor readings and sometimes payment details.

The challenges she lists are familiar to anyone who has shipped hardware. Traditional secure development lifecycles assume long-lived products with stable requirements, while gadgets ship fast and change constantly. A developer has to pick from 30 to 40 protocols. Firmware runs on microcontrollers with a limited software stack, so asymmetric crypto and trusted execution environments are often too heavy. And IoT security research is still young.

## How does BLE pairing protect the link?

BLE is the lightweight, low-power subset of classic Bluetooth, running in the 2.4 GHz band and governed by the Bluetooth SIG. Its security rests on Secure Simple Pairing, in four flavours:

- **Just Works**: for devices with little or no UI, and the weakest, prone to man-in-the-middle attacks.
- **Numeric Comparison**: a display with a yes/no button.
- **Passkey Entry**: a six-digit PIN.
- **Out of Band**: keys exchanged over another channel such as NFC or Wi-Fi Direct, the strongest option.

After pairing, traffic is encrypted with AES-128. The known weaknesses follow: the link is only as strong as the pairing method, eavesdropping on pairing can expose the keys, and then there is the fourth item on their list, the apps on the phone.

## The attack: no sniffer, just an app

Meghana runs the demo. The setup is a Mi Band 2 on firmware v1.0.1.81, the Mi Fit app v5.5.2 on a current Android phone, and Deep Armor's custom malware app configured with the band's Bluetooth address. An attacker sniffing the air near the band gets only ciphertext, encrypted with the long-term key. The problem sits one layer up: the phone's Bluetooth stack decrypts the BLE traffic before handing it to the app, and as Meghana Rao said at Conf42 Web 3.0 2022, "any app residing on the phone can sniff and fetch all the data that is being exchanged."

She waves her wrist to rack up steps. The count climbs in Mi Fit and, at the same moment, in the malware app's logs: 1026 steps and 30 calories in both. The malware reads the same GATT characteristics the legitimate app uses, identified by their UUIDs for step count and heart rate.

## Why does any app get this access?

On Android, all an app needs is the BLUETOOTH and BLUETOOTH_ADMIN permissions; on iOS, the Core Bluetooth framework. With those, any app can read or write the BLE channel just like the vendor's own app. Android's documentation even warns that apps holding these permissions should not misuse them, which is a policy, not a control.

In Meghana's words, the "device is trusting entire phone and all the apps on it." The fix is to shrink the trust boundary from the phone to the companion app: encrypt the payload with an app-specific key on top of the BLE link-layer encryption, so only the legitimate app can read what the band says.

## Who should watch

Mobile and firmware engineers building companion apps for wearables or any BLE peripheral, and security folks who threat-model IoT products. It is a 101 on BLE pairing plus one clean, memorable demo. Their closing advice is to bring device, phone, protocol and cloud into the secure development lifecycle and to run security continuously in CI/CD.

## Related Conf42 talks

- Syed Rehan on [zero trust security for IoT](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot), at the same event.
- Jonathan Williams on [overcoming IoT security threats from the start](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats) at Conf42 DevSecOps 2021.
- Brian Contos on [two million interrogated enterprise IoT devices](https://www.conf42.com/Incident_Management_2022_Brian_Contos_cameras_cacs_clocks_enterprise_iot).

[Watch Meghana Rao and Ananya M Gowda's talk](https://www.conf42.com/Web_30_2022_Meghana_Rao_Ananya_M_Gowda_bluetooth_mobile_wearables_ecosystems)

[Watch the talk on YouTube](https://youtu.be/FqJfXaAGogI).

## Watch the talk

[Attacking Bluetooth LE design and implementation in mobile + wearables ecosystems](https://www.conf42.com/Web_30_2022_Meghana_Rao_Ananya_M_Gowda_bluetooth_mobile_wearables_ecosystems) at Conf42 Web 3.0 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
