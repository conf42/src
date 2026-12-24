# In-car AI assistants have to earn their place behind safety

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/sre2025/in-car-ai-assistants-safety-first

In short: Ravinder Katla of General Motors at Conf42 SRE 2025 on AI in infotainment, from voice and driver monitoring to on-device privacy and a four-phase test regime.

Every feature in a car's infotainment system answers to the same boss: safety. At [Conf42 SRE 2025](https://www.conf42.com/sre2025), Ravinder Katla, an advanced infotainment systems integration engineer at General Motors, walks through how AI is reshaping the screen and voice assistant in your dashboard, and why each capability has to fit inside hard limits on compute, power, privacy and driver attention.

It is an overview from someone who integrates these systems, not a model-architecture talk. The value is in seeing the constraints an automotive engineer works under, which look very different from a cloud team's.

## Voice is the interface that matters most

Katla starts with the basics: infotainment is information plus entertainment, the display in front of the driver or in the centre console where you play media, change vehicle settings and, when parked, even play games. Talking to it is the fastest and least distracting way to use it, so voice recognition gets top billing. He describes accuracy on voice commands climbing from the low 80s percent in 2020 to the mid 90s by 2023, so a failed command went from routine to rare.

## More silicon, same safety budget

The computing story is about consolidation and growth. A car is a network of electronic control units, each owning a slice of functionality: body control, lighting, vehicle control, audio amplification. Katla traces how the number of processing units dedicated to infotainment-class work grew over a few model years, with throughput rising into trillions of operations per second, and the cost of core hardware rising with it. All of it sits under tight constraints: space in the dash, power draw that eats into EV range, memory to manage, and safety-critical operations that need performance guarantees.

## A co-pilot that watches the driver

Beyond voice, AI uses the cabin camera. Katla describes driver monitoring that reads eye movement and facial expression to spot distraction, illness or distress, and, after a crash or sudden event, connects to back-office systems and emergency services. Neural networks learn routines from repeated routes to warn about traffic or road closures ahead.

He breaks context-awareness into four parts: temporal analysis (day-of-week patterns), geo-pattern intelligence (for example recommending charging stations to EV drivers), behavioural patterns (media suggestions based on mood and preference), and a feedback loop: when you reject a suggestion, the system learns not to repeat it. That last one is the difference between a helpful assistant and one you mute forever.

## Privacy by keeping data in the car

The privacy section is the most transferable part for engineers outside automotive. Katla lists four techniques: on-device processing so sensitive data stays in the vehicle and less goes to vendors; differential privacy, adding noise so aggregates stay useful while individuals stay protected; federated learning, training across the fleet while raw data stays local; and time-limited storage, with personal data deleted automatically (for example when the car changes owner).

## Test it like a car, not like an app

Distraction mitigation drives the interface design: workload-adaptive UIs that simplify during demanding driving, multimodal input (voice, touch) that doesn't pull eyes off the road, and interruption management that tells a distracted driver to look back at the road. Validation runs in four phases: NHTSA guidelines and brand interaction standards, controlled-environment behavioural testing, driving-simulator validation, and real-world testing with test-fleet drivers whose feedback feeds the next iteration.

His future list: multimodal deep learning combining vision, audio and sensors; AI that interacts sensibly with semi-autonomous driving; augmented-reality information on the windshield; emotion-aware responses; and V2X communication between vehicles, networks and charging infrastructure.

## Who should watch

Engineers curious about edge AI under real-world constraints, anyone working on in-vehicle software, and privacy engineers looking for a tidy set of patterns. Not much here for SREs looking for cloud reliability practices, and the numbers on the slides are best treated as the speaker's industry summary.

## Related Conf42 talks

- [Driving Sustainability: Environmental Benefits of Efficient Power Moding in Vehicle Software](https://www.conf42.com/Machine_Learning_2025_Ravinder_Katla_sustainability_vehicle_software), Ravinder Katla's own follow-up at Conf42 Machine Learning 2025
- [Building Robust V2X Communication Networks in Go](https://www.conf42.com/Golang_2025_Utham_Kumar_v2x_communication_vehicles), Utham Kumar (Nanyang Technological University), Conf42 Golang 2025
- [Introduction to ADAS and Autonomous Driving](https://www.conf42.com/DevOps_2024_Rajesh_Reddy_computing_software_vehicles), Rajesh Reddy (ECARX), Conf42 DevOps 2024

[Watch Ravinder Katla's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Ravinder_Katla_evolution_ai_enhanced)

[Watch the talk on YouTube](https://youtu.be/orUSTrDn1lc).

## Watch the talk

[The Evolution of AI-Enhanced Automotive Infotainment Systems: Technical Innovations and Future Prospects](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Ravinder_Katla_evolution_ai_enhanced) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
