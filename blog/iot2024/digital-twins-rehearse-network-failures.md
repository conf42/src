# Break the twin, not the network - digital twins for IoT resiliency

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/digital-twins-rehearse-network-failures

In short: Dileesh Chandra Bikkasani (AT&T Labs) at Conf42 Internet of Things (IoT) 2024 on using digital twins to rehearse IoT network failures before they happen

You can't take down a production firewall to see what happens, but you can take down its copy. Dileesh Chandra Bikkasani, Lead Software Engineer at AT&T Labs, argued at Conf42 Internet of Things (IoT) 2024 that digital twins give IoT operators a safe place to rehearse outages, congestion and disasters, and a feedback loop that pushes the lessons back into the physical network.

It is a conceptual talk: definitions, a lifecycle, use cases and challenges, without a production case study or benchmark numbers. As a structured introduction to why network teams keep mentioning twins, it does the job.

## What is a digital twin, exactly?

"digital twins are nothing but a virtual replica of the actual physical system," Dileesh Chandra Bikkasani said at Conf42 Internet of Things (IoT) 2024. The important word is replica, not snapshot: a twin is fed near-real-time data from the physical system, so its state tracks reality. That is what separates it from the traditional approach he describes, where sensor data lands in a data lake, gets cleaned, and feeds machine-learning models that predict failures. That gives you a big table of data, not a model of the system you can poke.

Twins come at several levels: a single asset (a car, an aeroplane, a smart device), a process such as a manufacturing line from point A to point B, a whole system, or a network of systems. Anywhere you can get data out of IoT devices, he says, you can build one.

## The loop is the point

His lifecycle has four steps: collect the data (store and transmit it), evaluate and analyse it, simulate with different parameters, and link back to the physical system to apply the change. The car example makes it concrete: you can't crash a real car a hundred times, but you can run a hundred simulated crashes with different parameters and keep the setting that works. Once the data links are in place, that loop can be automated.

## Resiliency vs fault tolerance

He separates the two goals the twin serves. Network resiliency is the ability to withstand disruptions and recover quickly: less downtime, fewer service interruptions, data protected during outages. Fault tolerance is the ability to keep working when part of the system fails, rather than collapsing into a full outage.

IoT makes both harder: more interconnected devices, mixed protocols and standards, applications that need real-time data, latency and packet loss, security exposure and scale. With a hundred thousand connected devices, he notes, nobody can reproduce every failure in the physical world.

## What a twin lets you rehearse

The concrete wins he lists:

- **Proactive failure detection**: simulate device errors or congestion, such as 100,000 users hitting the network at once, and have systems ready.
- **Security drills**: simulate a firewall going down without touching real users.
- **Predictive maintenance**: forecast equipment failures and schedule maintenance with no impact on the live system.
- **Disaster recovery**: model an earthquake or a flood across interconnected systems, which is impossible to test physically.

Use cases span smart cities (energy grids that predict blackouts and fold in renewables, traffic and public transport flows), industrial IoT (machine health, lean manufacturing) and healthcare (remote patient monitoring through a digital replica of a patient's health).

## The hard parts

Twins inherit every data problem in the building. Integrating data from millions of sensors across databases and APIs while keeping it consistent and accurate is the first challenge. Scaling is the second: simulating a million devices is feasible, closing an automated feedback loop for all of them is much harder. The third is synchronisation, keeping the virtual model a faithful reflection of the current physical state, starting with setting it up exactly like the real world.

Looking ahead, he expects AI-driven twins that make autonomous decisions, 6G networks and ultra-reliable low-latency communication (URLLC) to speed up the data exchange, and twins that span industries.

## Who should watch

Network and IoT engineers new to digital twins who want the vocabulary and a mental model. Practitioners already running twins in production will find it familiar ground.

## Related Conf42 talks

- Tadeh Hakopian (Energy Vault) on [information and visualisation with digital twins](https://www.conf42.com/Internet_of_Things_IoT_2023_Tadeh_Hakopian_information_visualization_digital_twins) at Conf42 Internet of Things (IoT) 2023.
- Vinoth Manamala (TIBCO Software) on [AI-powered digital twins for smart manufacturing](https://www.conf42.com/Cloud_Native_2025_Vinoth_Manamala_digital_twins_manufacturing) at Conf42 Cloud Native 2025.
- Amod Darshane (CDW) on [network segmentation and zero trust for IoT](https://www.conf42.com/Internet_of_Things_IoT_2024_Amod_Darshane_cybersecurity_network).

[Watch Dileesh Chandra Bikkasani's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Dileesh_Chandra_Bikkasani_twin_network)

[Watch the talk on YouTube](https://youtu.be/RT-AdXd9vmo).

## Watch the talk

[Digital Twins for Network Resiliency and Fault Tolerance in IoT systems](https://www.conf42.com/Internet_of_Things_IoT_2024_Dileesh_Chandra_Bikkasani_twin_network) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
