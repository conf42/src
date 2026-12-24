# From web to headset - what XR development asks of software engineers

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/xr-development-for-web-engineers

In short: Gunjan Agarwal (Meta) at Conf42 Internet of Things (IoT) 2024 on the tools, constraints and AI shortcuts of building scalable AR/VR products

Moving from mobile or web to a headset means a frame budget, a physics engine and users who get motion sick if you miss either. Gunjan Agarwal, an engineering leader at Meta who previously worked at Nutanix and Amazon, gave software engineers a field guide to XR development at Conf42 Internet of Things (IoT) 2024: how it differs from 2D platforms, the tools that carry it, the challenges unique to it, and where AI shortens the work. She is explicit that the talk reflects her personal experience and independent research, not Meta's practices.

It is a foundations talk by design, broad rather than deep, and much of it transfers to 2D game and app development too.

## What changes when the screen is on your face?

XR is the umbrella for augmented reality (overlays like IKEA Place or Snapchat filters), virtual reality (full immersion on devices like Meta Quest or PlayStation VR) and mixed reality, where virtual objects behave as if they were part of the room (HoloLens, Meta Quest 3). She cites a projected market of over $250 billion by 2027.

"Unlike mobile and web, XR requires real time 3d environments," Gunjan Agarwal said at Conf42 Internet of Things (IoT) 2024, which brings 3D modelling, rendering and physics into a software engineer's day. Spatial awareness and low latency are non-negotiable, refresh rates typically 90 Hz or more, and shared spaces bring their own privacy concerns.

## The toolbox: game engines first

Her headset anatomy covers lenses and screens, tracking sensors and cameras, spatial audio and microphones, haptic controllers and the CPU/GPU, with realism coming from stereoscopic depth, spatial audio and a wide, tracked field of view.

On the software side, the core skill is a game engine such as Unity or Unreal, which provides 3D rendering, physics, real-time processing, spatial audio, animation scripting (C# in Unity), input from controllers, hand tracking and voice, scene management, asset stores and cross-platform builds. Engineers also need the artists' vocabulary: meshes, materials and shaders, render pipelines such as URP and HDRP, baked versus real-time lighting, VFX, animation, post-processing. For AR there are SDKs like Apple's ARKit, Google's ARCore and Vuforia, with 8th Wall, Wikitude, MAXST and DeepAR as alternatives.

## Challenges unique to XR

Creating a successful AR/VR product "is no small feat," she says, and her list explains why:

- **Hardware limits**: processing power, battery life (foveated rendering, which draws only where the user looks in full detail, saves both), weight and comfort, and displays where higher refresh rates cost heat and power.
- **Latency and motion sickness**: tracking of head, eyes and position must be real time, and predictive algorithms that anticipate the user's next move hide the remaining lag.
- **Tracking through multiple sensors**: fusing cameras, gyroscopes and accelerometers reliably.
- **Content**: detailed 3D models that still run on modest hardware, helped by level of detail and texture compression.
- **Testing**: a mix of simulated environments and real-world tests, plus automated stress tests of the rendering pipeline and sensor inputs.
- **User safety**: eye strain, discomfort and real-world hazards, handled with prompts to take breaks and boundary systems like Guardian.

## What makes an XR product scale

Her three levers: user experience design (spatial design, AR that works in bright sun and dim rooms, UI that adapts when users sit, stand or move outdoors), performance (low-latency architecture such as edge computing, optimised 3D content, adaptive streaming and compression to save bandwidth), and interoperability, building on standards and popular tools like Unity so apps run across devices and third-party developers can join.

## Where AI helps

The closing section sorts AI into three jobs. For developers: generating 3D models and textures (she names Midjourney and Leonardo.ai), procedural environments (Runway), AI-assisted physics and animation, and automated testing that finds edge cases humans miss. For users: personalised content, NLP-driven conversations with virtual characters (ElevenLabs), personalised spatial audio and emotion-aware adaptation in training, therapy and games. For creators: AI animation (DeepMotion), help drafting branching stories, real-time translation, and low-code platforms such as Unity Muse that lower the barrier to entry.

## Who should watch

Web, mobile and backend engineers considering a move into AR/VR, and technical leads scoping their first XR product. Experienced Unity developers will know most of the toolbox but may find the challenge checklist handy for onboarding.

## Related Conf42 talks

- Chiara Civardi and Petr Aubrecht (Payara Services) on [robotic applications at the edge](https://www.conf42.com/Internet_of_Things_IoT_2024_Chiara_Civardi_Petr_Aubrecht_robotics_applications_edge).
- Shradha Kohli (Salesforce) on [explainable AI for conversational interfaces in IoT](https://www.conf42.com/Internet_of_Things_IoT_2024_Shradha_Kohli_ai_interface).
- Dileesh Chandra Bikkasani (AT&T Labs) on [digital twins for IoT network resiliency](https://www.conf42.com/Internet_of_Things_IoT_2024_Dileesh_Chandra_Bikkasani_twin_network).

[Watch Gunjan Agarwal's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Gunjan_Agarwal_ar_vr_scalable)

[Watch the talk on YouTube](https://youtu.be/KNCPuOAlyq8).

## Watch the talk

[Shaping Tomorrow: Designing Scalable AR-VR Solutions](https://www.conf42.com/Internet_of_Things_IoT_2024_Gunjan_Agarwal_ar_vr_scalable) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
