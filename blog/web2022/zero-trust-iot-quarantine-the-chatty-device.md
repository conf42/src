# Zero trust for IoT means a quarantine group for the chatty device

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/web2022/zero-trust-iot-quarantine-the-chatty-device

In short: Syed Rehan (AWS) at Conf42 Web 3.0 2022 on applying zero trust to IoT fleets with least-privilege policies, Device Defender ML Detect and quarantine

A compromised IoT device should not be bricked, it should be quarantined: cut down to a deny-all policy while it keeps doing its job offline. At Conf42 Web 3.0 2022, Syed Rehan, Senior Global IoT Developer Evangelist at AWS, [maps zero trust principles onto IoT fleets](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot) and then demos the AWS IoT tooling that audits devices, spots anomalies with machine learning and moves misbehaving things into isolation.

It is a vendor talk, built on AWS services throughout, but the principles transfer to any fleet.

## What does zero trust mean for a device?

Syed starts from two definitions. NIST SP 800-207 moves defences from network perimeters to users, assets and resources, with no implicit trust based on network location or ownership. The UK's NCSC puts it more bluntly, and so does he: "Always assume network is hostile and each request is verified."

From there, five protection principles: paranoia (internal and external threats always exist), assume every device is hostile, a gatekeeper that authenticates and authorises every request, trusted devices are never trusted, and a guard that updates policies dynamically when a device is compromised or a laptop is stolen. He specifically calls out gatekeepers that cache an authorisation for days: authenticate every time.

## Which IoT practices carry the weight?

His list of AWS IoT security best practices is long, and a few stand out:

- **Decouple ingestion from processing.** Keep the control plane separate from the data plane, so you can lock a device out without touching the telemetry path.
- **Design for offline behaviour.** His example is his own internet-connected humidifier: locked out of the cloud, it should still humidify.
- **Lean data at the edge.** Filter and enrich locally (AWS IoT Greengrass runs compute at the edge), send only what matters to the cloud.
- **Personalise per device category.** A car, a fridge and a microwave need different policies and different responses.
- **Least privilege.** On wildcard policies he is direct: "if applying a star for everything, it's just not the right way to do."
- **Secure credentials at rest** with a hardware TPM, or a software one if the device has none.

## Let a model do the watching

The argument for machine learning is reaction time: a model can spot a compromise and quarantine a device faster than a human on call. Where devices are too small for ML, AWS IoT Device Defender security profiles watch metrics instead, notify through SNS, log to CloudWatch and trigger Lambda to move the device. Where they can, models are trained in the cloud with SageMaker and run as inference at the edge, even on a microcontroller or a Raspberry Pi.

## What the demo shows

The demo uses the open source AWS IoT Device Client and Greengrass to emulate real devices sending temperature, pressure and humidity:

- **Audit.** Device Defender checks against 14 best practices, ad hoc or on a schedule. His run flags devices sharing a certificate and an overly permissive policy, and a mitigation action fixes the policy.
- **Rule-based versus ML Detect.** Rule-based profiles need you to set thresholds (say, three authorisation failures in five minutes). ML Detect only asks how many data points raise and clear an alarm, but the model "needs 25,000 data points" before it activates, so his advice is to run a rule-based profile in the meantime.
- **Quarantine.** For a device whose policy allows every action on every IoT resource, a mitigation action adds it to a quarantine thing group whose policy is deny-all.
- **One view.** AWS Security Hub pulls Device Defender findings in alongside EC2 and S3 ones.

He also mentions AWS IoT secure tunneling for getting into a quarantined device over SSH tunnelled through MQTT to restore its firmware or state.

## Who should watch

Teams running device fleets on AWS IoT, and anyone writing a zero trust policy that has to cover things, not just people. If you are not on AWS, the first half is the portable part.

## Related Conf42 talks

- Meghana Rao and Ananya M Gowda on [attacking Bluetooth LE in wearables](https://www.conf42.com/Web_30_2022_Meghana_Rao_Ananya_M_Gowda_bluetooth_mobile_wearables_ecosystems), at the same event.
- Antoinette Hodes on [why IoT devices mandate a zero tolerance security architecture](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters) at Conf42 DevOps 2024.
- Thibault Koechlin on [crowd power and the internet's zero trust architecture](https://www.conf42.com/Chaos_Engineering_2021_Thibault_Koechlin_crowd_power_internets_zero_trust_architecture).

[Watch Syed Rehan's talk](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot)

[Watch the talk on YouTube](https://youtu.be/wdp1PSunTiw).

## Watch the talk

[Zero Trust Security with IoT](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot) at Conf42 Web 3.0 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
