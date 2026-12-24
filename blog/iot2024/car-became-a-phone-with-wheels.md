# How the car turned into a connected computer, from ECUs to Android Auto

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/car-became-a-phone-with-wheels

In short: Maksim Lykov (Google) at Conf42 IoT 2024 on how IT turned cars into connected devices, from 1980s ECUs to OTA updates, V2X and mobility as a service

Your car's first computer was there to keep it inside emissions limits; its latest one wants to read your messages aloud. At Conf42 Internet of Things (IoT) 2024, Maksim Lykov, Software Engineer at Google working on Android Auto (smartphone projection onto supported vehicle displays), traced how IT reshaped the automotive business across three pillars: smart connected vehicles, infotainment, and the trends that may make owning a car optional.

It's a history-and-outlook talk for a general technical audience, not an Android Auto internals session. If you want a coherent timeline of how cars became IoT devices, with the tensions spelled out, it does the job well.

## How did cars get their first computers?

Lykov's timeline starts in the 1980s with electronic control units (ECUs), introduced to improve engine performance and efficiency as emission rules tightened, which marked the shift from mechanical to electronically controlled systems. The 1990s added anti-lock brakes and airbag controllers built on sensors and microprocessors, plus CD changers and early navigation. The 2000s brought GPS, Bluetooth hands-free calling and telematics such as GM's OnStar, the first time cars talked to external systems. In-car entertainment itself goes back to the AM radios of the 1930s.

## Smartphones moved into the dashboard

The real break came in the 2010s. Apple CarPlay launched in 2014, with Android Auto shortly after, and the first carmakers to adopt CarPlay included Ferrari and Mercedes-Benz, followed by brands like Hyundai and Chevrolet. Phones brought navigation, music, messaging and voice assistants with them, and reset what drivers expect from a dashboard.

Lykov, who builds one of these platforms, is candid about the cost. Infotainment has become complicated, and touchscreens and voice commands can distract. "Drivers can easily become overwhelmed by too many options," Maksim Lykov said at Conf42 IoT 2024. His bar for in-car AI: it has to add real value without complicating the driving.

## OTA updates and V2X make the car a node

The IoT section covers two ideas. Over-the-air updates let vehicles receive navigation and infotainment upgrades, bug fixes and critical safety patches remotely, with Tesla as the benchmark that ships features like battery efficiency improvements without a service visit. Vehicle-to-everything (V2X) communication splits into V2V (other vehicles), V2P (pedestrians), V2I (infrastructure such as traffic lights) and V2C (the cloud), so a car can warn the one behind about sudden braking, and signals can tune traffic flow. He calls V2X early-stage but a cornerstone for coordinating autonomous vehicles.

## Why isn't autonomy here yet?

Autonomy is described on the usual five levels, from driver assistance to no human at all, and Lykov lists four blockers: technology reliability (he notes Waymo only operates autonomously in certain cities), regulatory approval (Tesla's Autopilot under legal scrutiny), safety in unpredictable situations, and public trust. Automation also lives in the factory, where he points to Tesla's robotics in battery assembly and painting.

## Will you still own a car?

Mobility as a service (MaaS) is the business model shift: ride-hailing such as Uber and Lyft, and subscriptions from Volvo and Porsche, where you can switch from a weekend sports car to something practical during the week. Lykov expects platforms that bundle ride sharing, public transport and bike rentals, and automakers such as BMW and Ford pivoting from selling cars to selling services.

The risks get a proper section. The 2015 Jeep Cherokee remote takeover is his reminder that connected cars are attack surface, and V2X widens it. Cars also collect a lot of data about drivers, habits and locations, which brings GDPR-style obligations. His closing trends are personalisation, blockchain for vehicle history and supply chains, quantum computing for real-time route optimisation, and VR (Audi's virtual showrooms, BMW's training). He cites McKinsey's projection of an automotive software and electronics market of about $462 billion by 2030.

## Who should watch

Engineers moving into automotive or connected-vehicle work who want the big picture, and IoT folks curious how the car industry thinks about software. If you already work on V2X or in-vehicle platforms, it's a refresher.

## Related Conf42 talks

- Utham Kumar on [V2X communication for vehicles](https://www.conf42.com/Golang_2025_Utham_Kumar_v2x_communication_vehicles) at Conf42 Golang 2025.
- Rajesh Reddy on [computing and software in vehicles](https://www.conf42.com/DevOps_2024_Rajesh_Reddy_computing_software_vehicles) at Conf42 DevOps 2024.
- Spandana Sagam and Govardhan Reddy Kothinti on [securing mobility and transportation](https://www.conf42.com/DevSecOps_2024_Spandana_Sagam_Govardhan_Reddy_Kothinti_mobility_vehicles_transportation) at Conf42 DevSecOps 2024.

[Watch Maksim Lykov's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Maksim_Lykov_it_automotive_business)

[Watch the talk on YouTube](https://youtu.be/vSt7DWFwr64).

## Watch the talk

[IT Revolution in the automotive business](https://www.conf42.com/Internet_of_Things_IoT_2024_Maksim_Lykov_it_automotive_business) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
