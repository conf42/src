# A digital twin is only as good as your sensor inventory

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/iot2023/digital-twins-start-with-the-boring-parts

In short: Tadeh Hakopian (Energy Vault) at Conf42 IoT 2023 on digital twins for buildings: inventory the devices and agree the terms before the 3D model

The 3D model is the part of a digital twin everyone wants to demo, and the last part you should build. At Conf42 IoT 2023, Tadeh Hakopian, Program Manager at Energy Vault, gives a practical tour of digital twins for buildings and industrial sites, and his advice keeps coming back to the unglamorous order of work: know your devices, agree your vocabulary, get the data chain working, and only then pick a visualisation.

It is an overview talk, broad rather than deep, from someone with a construction and design background who has clearly sat in meetings where telecom, security and architecture people used the same word for three different things.

## What is a digital twin, minus the marketing?

A digital representation of a physical object or system, updated in real time. His ingredients are IoT, cloud and data. His use cases run from factory robot arms to vehicles, wearables, building energy use and a bridge tracked for displacement over time. The benefits are the ones facility managers care about: live status without sending someone out, maintenance history in one place instead of binders, and predictions from that history.

## Why start with standards?

Because there are too many of them, not too few. His point is that the gap is shared terminology, not technical specifications, and he points to the Digital Twin Consortium as the body trying to harmonise the language. Even a phrase like structured store of information can mean a SQL database, GIS, CAD, point clouds or IoT streams, so spell it out early.

## What does the stack look like?

Devices connect to a gateway (the device usually has none of its own, and a remote site with poor bandwidth makes that a real bottleneck), then middleware stores and processes the data, then applications present it. He uses Azure Digital Twins, IoT Hub and Cosmos DB as one worked reference, notes AWS and others have equivalents, and shows a Palantir Foundry ontology model on live flight data. His honest warning on tooling: "There isn't anything so far that I would really say you can rely on for the next couple of years, at least, maybe longer."

So: keep it simple and inventory first. "If you don't know what you got, you can't use it," Tadeh Hakopian said at Conf42 IoT 2023. A home already has thermostats, cameras and door cameras; an Arduino board stuck to a wall can report temperature. His best example is small hygrometers retrofitted to catch leaks, since leaks routinely cause damage in the hundreds of thousands of dollars, so a modest investment heads off a serious cost overrun. At the other end of the scale sits Ford's Dearborn plant, with its major equipment on IoT and mapped in 3D.

## Which visualisation should you pick?

The one your end user can read. He walks through 3D models (an Autodesk example with hourly temperature and lighting per room; most projects already have a model you can reuse, or you can scan one with Matterport or a phone), VR for remote equipment training, plain floor plans for occupancy and that one cold corner, and asset clusters, like a hospital locating its gurneys. That last one solves a real problem: when Gus from facilities is off for the day, nobody knows where anything is. Game engines handle the messy part, merging incompatible engineering formats through Datasmith into Unreal. Helsinki's city-scale twin is built on CityGML.

## How do you get one funded?

Owners pay, so build the business case: understand the RFP, run a pilot, describe the ROI so the accountants are happy too. Get on the leading edge of adoption, because joining late means a rushed kludge, and he has worked on many. Then treat it as a cycle: assess, plan, document, train, release, analyse, update, repeat.

## Who should watch

Engineers and project managers new to digital twins, especially in buildings and facilities, who want the map before the territory. If you already run a twin in production, this is a refresher, not new ground.

## Related Conf42 talks

- Dileesh Chandra Bikkasani on [digital twins for network resiliency and fault tolerance in IoT systems](https://www.conf42.com/Internet_of_Things_IoT_2024_Dileesh_Chandra_Bikkasani_twin_network) at Conf42 IoT 2024.
- Vinoth Manamala on [AI-powered digital twins for smart manufacturing](https://www.conf42.com/Cloud_Native_2025_Vinoth_Manamala_digital_twins_manufacturing) at Conf42 Cloud Native 2025.
- Nikhil Kassetty on [AI and digital twins for financial risk and asset optimisation](https://www.conf42.com/Machine_Learning_2025_Nikhil_Kassetty_optimization_twins_decisions) at Conf42 Machine Learning 2025.

[Watch Tadeh Hakopian's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Tadeh_Hakopian_information_visualization_digital_twins)

[Watch the talk on YouTube](https://youtu.be/sLq9c7J78XU).

## Watch the talk

[The Next Phase of IoT - Information and Visualization with Digital Twins](https://www.conf42.com/Internet_of_Things_IoT_2023_Tadeh_Hakopian_information_visualization_digital_twins) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
