# Your printers and cameras are the attacker's favourite foothold

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/iot-security-stuck-in-1995

In short: Brian Contos (Phosphorus Cybersecurity) at Conf42 Incident Management 2022 on what interrogating two million IoT devices says about enterprise security

Somewhere on your network there is an APC UPS whose username and password are both apc, in lowercase. At Conf42 Incident Management 2022, Brian Contos, Chief Security Officer at Phosphorus Cybersecurity, drew on five years of research and over two million interrogated devices to argue that enterprise IoT security is roughly where IT security was in 1995: nobody knows what they have, firmware is ancient, default passwords are the norm, and attackers know it.

He works for a vendor in this space and says so; the last part of the talk describes the category of product Phosphorus sells, and names competitors too. The first two thirds are threat intelligence.

## What counts as XIoT?

He uses XIoT for three overlapping groups: enterprise IoT (printers, VoIP phones, KVM switches, UPSes), network devices (NAS, wireless access points, load balancers, switches) and OT, the PLCs and SCADA kit in manufacturing, energy and utilities. They are purpose-built, they mostly run Linux, Android, BSD or a real-time OS such as VxWorks, they're networked, and they can't run endpoint security.

## How bad are the numbers?

An admittedly unscientific Shodan search turned up about 5 million exposed cameras, over a quarter of a million VoIP phones, about 83,000 printers and, for reasons he can't explain, more than 13,000 UPS systems.

Inside organisations, the Phosphorus data is worse:

- About three to five XIoT devices per employee, so a 10,000-person company has 30,000 to 50,000.
- When asked to guess their count up front, organisations are consistently off by 40% to 60%.
- About half the devices run default passwords, and for UPS systems it's close to 100%.
- 26% run end-of-life firmware; the other 74% have firmware that is six years old on average.
- About 50% carry CVSS 8 vulnerabilities and another 18% carry 9s and 10s, so 68% have high or critical CVEs.

On getting in, Brian Contos said at Conf42 Incident Management 2022 that you check whether a device is internet-accessible and whether it runs default credentials: "That's all the hacking is involved, if you can call it hacking."

On the APC defaults, Phosphorus has a standing offer: find one UPS with the password changed and everyone in the company gets a steak dinner. "We've been eating a lot of chicken."

## What are attackers doing with them?

Mostly using them as a quiet base. His case studies:

- **Fronton**, an XIoT hacking tool built by contractors for Russia's FSB, later stolen and leaked online by the Digital Revolution group.
- **Hikvision**: in August 2022, over 80,000 cameras were found exposed and vulnerable to a critical command injection flaw, across more than 2,000 organisations in about 100 countries, with a patch available since September 2021. In his testing, some banned camera brands switch the indicator light to red, meaning off, while continuing to record and send audio and video.
- **Mirai** (2016): Shodan, Telnet and a handful of common passwords were enough to build a botnet that hit Reddit, Netflix, Sony, PayPal, Twitter and GitHub. Because of white-labelling and shared libraries, the same weaknesses spread to printers and phones, and he still finds devices with Mirai on them.
- **QuietExit**, reported by Mandiant in May 2022: attackers got in through a laptop, pivoted to network devices and cameras, installed Dropbear SSH for reverse tunnels, then used those devices to call Exchange and Microsoft 365 APIs and pull email from executives, corporate development and security staff. They stayed undetected for over a year and a half.
- **RSOCKS**, a Russian botnet made up mainly of OT devices, rented out from about $30 a day and taken down by the US, UK, Germany and the Netherlands.
- **The Siemens S7 crash**: unauthenticated packets to TCP port 102 knock a PLC over, so it can't raise an alarm when a set point is breached. Siemens' advice was 1995-grade: update firmware, enable access control, set a password, disable protocols you don't use.

Some organisations only notice their cameras mining cryptocurrency when the power bill arrives.

## Which devices are the worst?

KVM switches (one shipping on an Ubuntu release about a decade old), lights-out management ports (iDRAC, iLO, IPMI) with no password, smart racks whose firmware updates need a power cycle so nobody schedules them, and physical access controllers. On one engagement at a large financial services company, his team could open and close 6,400 doors, front door included, without hacking anything.

Printers are promiscuous: wired, wireless, Bluetooth, every protocol, plus a 60-80 GB disk to hide in. One customer had hundreds compromised, used to pull data from IT systems and exfiltrate it over ICMP. VoIP phones and video-conferencing kit share builds, including one major vendor's phone shipping with undocumented SSH and a default login. And the top offender is security cameras: laptop-class hardware, thousands per enterprise (one casino has over 50,000), and nobody agrees whose job they are.

## What actually fixes it?

His remediation sequence: discover by talking to each device in its own protocol rather than scanning (malformed packets can crash a 1990s PLC) or sniffing encrypted traffic or trusting MAC prefixes; update firmware with path awareness, including downgrading to dodge a fresh CVE, and with 100% device identification so a $2 million MRI machine never gets printer firmware; harden (for example only SSH and HTTPS on ports 22 and 443); enrol credentials into existing PAM tools such as CyberArk with each device's password quirks; fix expired, self-signed and outdated-TLS certificates; re-interrogate daily to catch drift from a paperclip reset; and report trends into Splunk or ServiceNow. VLANs alone, he says, are a sandwich bag duct-taped over a bleeding hand.

## Who should watch

Security and incident response teams whose asset inventory stops at laptops and servers. Read the final section as a product category overview from someone who sells in it.

Related talks: [Jonathan Williams on IoT security threats](https://www.conf42.com/DevSecOps_2021_Jonathan_Williams_IoT_Security_Threats), [Andrey Slastenov on IoT, 5G and DDoS threats](https://www.conf42.com/DevSecOps_2023_Andrey_Slastenov_iot_5g_devices_ddos_threat_landscape), and [Antoinette Hodes on IoT devices and saving toasters](https://www.conf42.com/DevOps_2024_Antoinette_Hodes_iot_devices_saving_toasters).

[Watch Brian Contos's talk](https://www.conf42.com/Incident_Management_2022_Brian_Contos_cameras_cacs_clocks_enterprise_iot)

[Watch the talk on YouTube](https://youtu.be/9zoTHH0Rx-k).

## Watch the talk

[Cameras, CACs & Clocks: Enterprise IoT Security Sucks - A Story of Two Million Interrogated Devices](https://www.conf42.com/Incident_Management_2022_Brian_Contos_cameras_cacs_clocks_enterprise_iot) at Conf42 Incident Management 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
