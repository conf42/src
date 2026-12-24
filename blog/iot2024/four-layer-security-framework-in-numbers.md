# A four-layer security framework, measured in milliseconds

Conf42 Blog, 2026-12-07. https://www.conf42.com/blog/iot2024/four-layer-security-framework-in-numbers

In short: Chakradhar Sunkesula (Compass) at Conf42 Internet of Things (IoT) 2024 on a zero-trust framework across network, authentication, authorization and APIs

Cutting the time to detect unauthorised access from 127 hours to under 3 minutes is the kind of number that makes a security team sit up. Chakradhar Sunkesula, Engineering Manager at Compass, quoted it at Conf42 Internet of Things (IoT) 2024 while walking through a multi-layered security framework with four pillars: network security, authentication, authorization and API security, all built on zero-trust principles.

The talk title promises IoT ecosystems; the talk itself is about securing cloud platforms, which is where most IoT data and device APIs end up. Expect a framework with a lot of metrics, not device firmware.

## Why perimeter security stops working

Sunkesula sets the scene with figures: worldwide public cloud spending of 545.8 billion dollars in 2023, an average of 43 cloud security incidents a month per organisation, 75% of them preventable, and a global shortage of about 4 million cybersecurity professionals. Perimeter models, built for on-premises networks, assume that whatever is inside can be trusted. In a distributed cloud, that assumption is the vulnerability.

## Layer 1: never trust the network

Zero trust means every request is authenticated and authorised regardless of where it comes from. In practice: front-end services, back-end services and databases sit in separate subnets, so a compromised segment doesn't hand over the rest. He reports an 85% reduction in lateral movement attacks from that isolation, and 99.97% of password spray and encryption key theft attempts thwarted with dynamic access control.

On top sits detection. ML-driven traffic analysis cut false positives by 92% while keeping 99.2% accuracy on real threats. Digital tripwires brought threat dwell time under 24 hours, with automated responses neutralising threats within milliseconds of detection.

## Layer 2: authentication that profiles behaviour

Instead of trusting a username and password, the system classifies each login attempt by location, device type, usage pattern and time of access. It handles 1.2 million authentication requests a day with response times under 200 milliseconds, and he credits it with blocking 99.7% of credential abuse attempts. AI-driven attack simulations keep testing it.

Token security uses risk-based lifetimes: a token's validity shrinks or grows with the user's behaviour and environment. Compared with fixed lifetimes, successful token exploitation dropped 91%. The kill switch is the memorable piece: it watches more than 30 behavioural patterns and revokes access across all contexts in under 100 milliseconds when something looks wrong.

"The ability to revoke access so quickly prevents attacker from maintaining a foothold in the system," Chakradhar Sunkesula said at Conf42 Internet of Things (IoT) 2024.

## Layer 3: least privilege, continuously

Authorization processes about 1.5 million decisions a day and automatically revokes excess permissions, which is how it fights privilege creep. Continuous permission auditing and dynamic privilege adjustments (3 million modifications a day, by his figure) are behind the 127-hours-to-3-minutes detection improvement, and they cut the time to revoke compromised privileges from 12 hours to milliseconds.

## Layer 4: APIs as the front door

The API layer validates 2.3 billion requests a day with response times under 50 milliseconds, using schema enforcement, rate limiting against denial of service, and input sanitisation against SQL injection and cross-site scripting. An anomaly detection model trained on more than 500 billion API requests evaluates 235 parameters per transaction and learns dynamic baselines across 89 usage patterns; he reports a 94% drop in false positives.

## How much of this transfers?

The headline outcomes he gives are a 99.97% detection rate for sophisticated attacks, 94% faster detection than traditional systems and a 76% lower cost per incident. The talk doesn't explain how these were measured or on which systems, so treat them as the speaker's reported results. The structure is the reusable part: four layers, each with a prevention control and a detection control, each with a latency budget.

## Who should watch

Platform and security engineers designing zero trust for cloud backends, including the ones behind IoT fleets. If you want a checklist of controls per layer with target numbers to argue about, this is it.

## Related Conf42 talks

- Amod Darshane on [network segmentation and zero trust for IoT](https://www.conf42.com/Internet_of_Things_IoT_2024_Amod_Darshane_cybersecurity_network), also at Conf42 Internet of Things (IoT) 2024.
- Vaibhav Anil Vora on [zero trust from perimeter defence to continuous verification](https://www.conf42.com/Machine_Learning_2025_Vaibhav_Anil_Vora_zero_trust_security) at Conf42 Machine Learning 2025.
- Syed Rehan on [zero trust security with IoT](https://www.conf42.com/Web_30_2022_Syed_Rehan_zero_trust_security_iot) at Conf42 Web 3.0 2022.

[Watch Chakradhar Sunkesula's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Chakradhar_Sunkesula_security_ai)

[Watch the talk on YouTube](https://youtu.be/vBg5CbitkFA).

## Watch the talk

[Securing IoT Ecosystems: AI-Driven Multi-Layered Defense Framework for Threat Detection and Prevention](https://www.conf42.com/Internet_of_Things_IoT_2024_Chakradhar_Sunkesula_security_ai) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
