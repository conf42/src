# Testing IoT end to end means mocking the probe, not the patient

Conf42 Blog, 2026-12-18. https://www.conf42.com/blog/iot2023/mock-the-probe-not-the-patient

In short: Vipin Jain (Metacube Software) at Conf42 IoT 2023 on testing IoT end to end by splitting the system into layers and mocking each one

Assembling the whole IoT system and then testing it feels like the honest way to do end-to-end testing. At Conf42 IoT 2023, Vipin Jain, QA Head and Project Delivery Manager at Metacube Software, argues it is mostly the slow way: break the system into layers, give each block a clean interface, and automate around the blocks with stubs and virtual assets, so you find the broken protocol before the whole rig is built.

It is a strategy talk built around one worked example, not a tool demo. If you test software and someone just handed you a device, it is a good map of where to start.

## Why not just test the assembled system?

Jain lists what goes wrong with the build-it-all-then-test habit most organisations follow. It does give a realistic simulation of the end user's experience, but the assembled system can't simulate every situation, building it is time-consuming and costly, and errors surface late, when a fix means reworking the setup and pushing back time to market.

IoT makes that worse for reasons he spells out: multi-layered systems, dissimilar technologies from low-level microcontrollers to server code, features that span layers, incompatible protocols between devices, and teams that sit far apart and write use cases that don't match. Then there's the deceptive simplicity of a device with almost no UI. Vipin Jain said at Conf42 IoT 2023: "I can write 100 test cases and can say that look, everything is working fine, but those 100 test cases are actually just testing the code which is written, which can be only 10% of the entire architecture".

He also walks through how IoT architecture grew from two layers to three to the seven-layer model in use today (physical devices, connectivity, edge computing, data accumulation, data abstraction, application, collaboration and process). Every one of those layers is a place to apply test logic, and that is the base of his strategy.

## A glucose monitor makes the stakes concrete

The running example is a blood glucose tracking system: a wearable sensor patch, an insulin injector, a smartphone acting as middleware, and a cloud healthcare system that compares readings against the patient's history, flags unwanted patterns, alerts medical staff, and can push a dosing change back to the injector. If the patient can't respond, the system can send GPS data so an ambulance finds them.

That one product covers sensors, wireless hops to the phone, cloud storage, bandwidth, a human consultation queue and an actuator that injects a drug. Asking whether it works end to end is a lot of questions in one sentence.

## Deconstruct, then isolate

His answer has two halves. First, deconstruct the system into perception, network, middleware, business and application layers, which only works if the system was designed to come apart into small blocks with well-defined interfaces. Testability is a design requirement, the same way automation has to be built into code before automation engineers can use it.

Second, isolate components and test early. For the glucose probe, dipping a sensor into a liquid with a known glucose level is neither practical nor scalable. Instead, intercept the `ReadProbe()` call and redirect it to a stub or mock that returns reasonable values, hard-coded or read from a test data store. The probe drops out of the test, and everything downstream becomes automatable.

The server side gets the same treatment. A Node.js stub covers simple responses; for richer cases he recommends service virtualization, which can answer by input pattern, record real traffic and replay it, and even switch between the real system and a virtual asset. The prioritised queue of medical consultants, humans in the loop, is exactly the part you replace with a virtual equivalent.

## Unit or functional tests? Both, on purpose

On the old argument, his recommendation is a blended approach. Unit tests matter more as complexity grows and pinpoint root causes quickly, but they are expensive, need an engineer to write them, and are brittle because they sit so close to the code. Functional tests break less often but make systemic bugs hard to trace. For the messaging layer, where MQTT or HTTP carry JSON or proprietary binary payloads over publish-subscribe or request-response, simple Python scripts work for a few scenarios but stop scaling once you go from a few hundred to a few thousand.

His closing line is the fair summary: "IoT testing is challenging, but it is not difficult."

## Who should watch

QA leads and test engineers moving from web or mobile into connected devices, and embedded teams who want a vocabulary for talking to them. It stays at strategy level: no framework recommendations by name, no code.

## Related Conf42 talks

- Stefan Raus on [testing on Arm and FPGA hardware](https://www.conf42.com/DevOps_2025_Stefan_Raus_arm_fpga_testing) at Conf42 DevOps 2025.
- Barkatul Mujauddin on [API testing](https://www.conf42.com/Cloud_Native_2023_Barkatul_Mujauddin_api_testing) at Conf42 Cloud Native 2023.
- Ram Mohan Rao Chukka on [improving end-to-end testing with KUTTL](https://www.conf42.com/Kube_Native_2023_Ram_Mohan_Rao_Chukka_kuttl_improve_e2e_testing) at Conf42 Kube Native 2023.

[Watch Vipin Jain's talk](https://www.conf42.com/Internet_of_Things_IoT_2023_Vipin_Jain_endtoend_testing_strategy)

[Watch the talk on YouTube](https://youtu.be/4DFHN2w9mzw).

## Watch the talk

[End-to-end testing strategy for IoT systems](https://www.conf42.com/Internet_of_Things_IoT_2023_Vipin_Jain_endtoend_testing_strategy) at Conf42 Internet of Things (IoT) 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
