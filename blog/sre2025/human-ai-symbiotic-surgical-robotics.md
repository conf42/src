# Surgical robots work best as partners that learn from surgeons

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/sre2025/human-ai-symbiotic-surgical-robotics

In short: Rajarshi Tarafdar of JP Morgan Chase at Conf42 SRE 2025 on human-AI symbiotic robotics, from tremor filtering to bidirectional learning in surgery.

The goal of an AI-assisted surgical robot is not to replace the surgeon; it is to steady the hand, sharpen the view and take on the mechanical work so the human can focus on judgment. At Conf42 Site Reliability Engineering (SRE) 2025, Rajarshi Tarafdar of JP Morgan Chase presented human-AI symbiotic robotics: systems built on a continuous feedback loop where both the person and the machine get better over time.

It is an unusual talk for an SRE conference, and that is part of its appeal. Swap "surgery" for "production" and many of the design questions (latency budgets, intent prediction, human override, accountability) are ones reliability engineers argue about every week.

## Four subsystems, one loop

Rajarshi describes the architecture as four integrated subsystems: multimodal perception through sensor fusion, an AI prediction engine built on machine learning, physical actuators for precise mechanical response, and bidirectional interfaces that carry communication both ways between human and AI. Sensors collect the environment, the models learn from real-time feedback, and the actuators turn computed decisions into physical movement.

The surgical use case is where the numbers live. He cites improvements in decision latency, tissue manipulation accuracy, minor complication rates and patient stay, plus about a 25% reduction in unnecessary instrument movements and a cognitive load reduction of around 28%. The point he draws is that the surgeon's attention moves from routine mechanics to critical decisions.

## Superhuman precision, human limits

The case for robotics in microsurgery starts from human limits: natural hand tremor, precision that degrades with fatigue, and limited visual perception at small scales. AI-assisted systems answer with tremor filtering, motion scaling and magnified visual feedback, holding sub-millimetre precision in the most demanding procedures. Rajarshi argues this makes some procedures possible that were previously too risky for patients.

## The hard parts are latency, intent and proof

He does not oversell. The technical challenges he lists are latency management for critical applications, which needs new communication protocols and computational architectures; intent prediction, where current algorithms reach about 94.2% accuracy in predictable scenarios but struggle with novel situations and expert techniques that deviate from training patterns; and safety verification, since formally verifying these systems remains hard.

That middle one should sound familiar. A model that is right 94% of the time on the happy path and unsure on the long tail is exactly the shape of every on-call problem with ML in it.

## Learning goes both ways

The most interesting idea is bidirectional learning. Surgeons teach the system their techniques, which get captured and encoded into the models, while the AI feeds back insights that improve human decision-making. Communication runs over several channels at once: voice commands and confirmations, gaze tracking for attention-based control, gesture recognition, and haptic feedback for force and touch.

Ethics gets its own section: clear boundaries on the AI's decision authority with meaningful human oversight, protocols for collecting surgical data with patient consent, frameworks for attributing responsibility when outcomes come from joint decisions, and equitable access across health systems and regions. Rajarshi closes by pointing the same principles at manufacturing, space exploration, disaster response and micro-scale scientific work.

## Who should watch

Engineers curious about human-in-the-loop AI beyond chat interfaces, anyone working on robotics or medical devices, and SREs who want a fresh angle on latency and override design. This is a high-level overview of the field rather than an implementation walkthrough, and it is not about running production systems.

## Related Conf42 talks

- [Advanced Analytics and AI in Clinical Robotics and Healthcare](https://www.conf42.com/Robotics_2025_Srinivasa_SKN_Ambati_healthcare_analytics_ai) by Srinivasa SKN Ambati stays in the clinic with a data focus.
- [Real-Time Embedded AI for Deterministic, Adaptive, and Sustainable Robotics](https://www.conf42.com/DevOps_2026_Rasmi_Ranjan_Nayak_embedded_robotics_ai) by Rasmi Ranjan Nayak tackles the latency problem on the device.
- [At the Edge of Robotic Applications](https://www.conf42.com/Internet_of_Things_IoT_2024_Chiara_Civardi_Petr_Aubrecht_robotics_applications_edge) by Chiara Civardi and Petr Aubrecht covers industrial robotics at the edge.

[Watch Rajarshi Tarafdar's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rajarshi_Tarafdar_human_ai_symbiotic)

[Watch the talk on YouTube](https://youtu.be/L1kRpdRSlMw).

## Watch the talk

[Human-AI Symbiotic Robotics: Revolutionizing Precision in Collaborative Systems with Data-Driven Advancements](https://www.conf42.com/Site_Reliability_Engineering_SRE_2025_Rajarshi_Tarafdar_human_ai_symbiotic) at Conf42 Site Reliability Engineering (SRE) 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
