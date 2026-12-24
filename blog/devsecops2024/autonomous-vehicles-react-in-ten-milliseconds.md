# Self-driving cars react in 10 ms, regulation and security take years

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/autonomous-vehicles-react-in-ten-milliseconds

In short: Spandana Sagam (General Motors) and Govardhan Reddy Kothinti (Aptiv) at Conf42 DevSecOps 2024 on what autonomous vehicles promise and what blocks them

A human driver needs about 250 milliseconds to react; an autonomous vehicle needs about 10. At Conf42 DevSecOps 2024, Spandana Sagam, Senior HIL Development Engineer for autonomous and automated driving at General Motors, and Govardhan Reddy Kothinti, Functional Safety Manager at Aptiv, give a two-part overview of autonomous vehicles (AVs): what they could do for safety, cities and logistics, and the regulatory, cybersecurity and social problems that decide how fast any of it arrives.

It is a short, high-level talk for a general audience, not an engineering deep look at sensor fusion or safety cases. Sagam covers the benefits, Kothinti the challenges.

## What makes the safety case?

Sagam starts with the technology: AI, machine learning and sensor fusion giving the vehicle a 360-degree view and real-time decisions. The sensor stack lists LIDAR for 3D mapping, radar for detection in any weather, cameras for object recognition and ultrasonic sensors for close range, with automation graded from level 0 (none) to level 5 (full).

The safety argument rests on one figure: human error contributes to 94% of serious traffic crashes, by NHTSA's count. A machine that brakes or steers around an obstacle in milliseconds, keeps watching all the time and follows traffic rules consistently removes much of that. The 10 ms versus 250 ms comparison is the headline number.

## What would it do to cities and freight?

The urban argument is about ownership. Spandana Sagam said at Conf42 DevSecOps 2024: "AV can be used as a shared fleet, reducing the number of cars on the roads." Fewer private cars means less parking, and she cites a potential drop in parking from 14% to 5% of urban land, space that could become parks and pedestrian zones. She also lists less congestion, better links with public transport and more independence for elderly and disabled people.

For logistics, the point is hours. Autonomous trucks can run 24/7, where human drivers are limited by regulation. Add fewer human errors, better fuel efficiency and AI route optimisation for predictable delivery times, plus drones for last-mile deliveries.

## What stands in the way?

Kothinti, who has spent more than 18 years on safety-critical embedded, avionics and autonomous systems, takes the second half, and it is the part closest to this conference's subject.

**Regulation.** Testing rules are currently state by state. He argues for global frameworks that settle safety, liability and insurance, and that evolve with the technology.

**Cybersecurity.** Govardhan Reddy Kothinti said at Conf42 DevSecOps 2024: "These vehicles are interconnected with cloud based systems and communicate with the surrounding infrastructure." Every one of those links is an attack surface, and an attack on an AV can reach vehicle control. His minimum: strong encryption and intrusion detection. A security engineer would want threat models and update chains here, and the talk stays at the level of naming the risk.

**Infrastructure.** Smart roads, high-precision GPS and 5G networks all need significant investment before AVs can run safely at scale.

**Environment.** Electric autonomous vehicles have no tailpipe emissions, and optimised driving and less congestion could cut energy use by up to 60%. The slides also list the counterweights: more vehicle miles travelled and the energy demand of the AV technology itself.

**Ethics and society.** The trolley problem, how an AV chooses in an unavoidable crash, is still open. The vehicles collect large amounts of location, behaviour and environment data, which must be protected to keep public trust. Benefits should reach underserved and rural communities, not only rich city centres. And jobs that depend on human drivers will shrink, so he calls for retraining programmes.

## Who should watch?

Engineers curious about AVs who want the whole picture in one sitting, and security folks looking for a reminder of how connected vehicles widen the attack surface. If you want the details of an automotive security architecture or a functional safety process, this talk only sets the scene.

## Related Conf42 talks

- Rajesh Reddy on [software-defined vehicles and computing](https://www.conf42.com/DevOps_2024_Rajesh_Reddy_computing_software_vehicles) at Conf42 DevOps 2024.
- Utham Kumar on [V2X communication for vehicles](https://www.conf42.com/Golang_2025_Utham_Kumar_v2x_communication_vehicles) at Conf42 Golang 2025.
- Ravinder Katla on [sustainability in vehicle software](https://www.conf42.com/Machine_Learning_2025_Ravinder_Katla_sustainability_vehicle_software) at Conf42 Machine Learning 2025.

[Watch Spandana Sagam and Govardhan Reddy Kothinti's talk](https://www.conf42.com/DevSecOps_2024_Spandana_Sagam_Govardhan_Reddy_Kothinti_mobility_vehicles_transportation)

[Watch the talk on YouTube](https://youtu.be/fNMUJ51d17A).

## Watch the talk

[Securing the Future of Mobility: Autonomous Vehicles, Safety, and the Path to Smarter Transportation](https://www.conf42.com/DevSecOps_2024_Spandana_Sagam_Govardhan_Reddy_Kothinti_mobility_vehicles_transportation) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
