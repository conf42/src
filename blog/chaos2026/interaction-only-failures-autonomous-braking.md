# Two safe degradations, one hazardous combination: the AEB edge case

Conf42 Blog, 2026-12-03. https://www.conf42.com/blog/chaos2026/interaction-only-failures-autonomous-braking

In short: General Motors' Govardhan Reddy Kothinti at Conf42 Chaos Engineering 2026 screens 5,544 braking scenarios: 209 fail only when delay and weak braking combine.

Testing one fault at a time can pass every check and still miss the failure. At [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026), Govardhan Reddy Kothinti, Software Design Safety Architect at General Motors, shows a small, reproducible way to find the cases where two individually manageable degradations are hazardous together. His example is automatic emergency braking (AEB), and he is careful about the claim: the results are analytical, from a screening model, not measured vehicle performance or hardware validation.

## The train you still miss

He opens with a commute. You normally reach the station at 8:50 for a nine o'clock train, a 10-minute buffer. Leave six minutes late and you arrive at 8:56; hit six minutes of traffic and you arrive at 8:56. Do both and you arrive at 9:02 and miss it. "Nothing mysterious happened": the two delays drew on the same budget.

## A distance budget for braking

In the AEB version the budget is distance. The stopping margin is the available space, minus speed times sensing-and-response delay, minus braking distance (speed squared over twice the effective deceleration). A negative margin means the model needs more room than exists. A case is **interaction-only** when the joint margin is negative but both one-factor comparisons are not: restore normal braking and keep the delay, restore the delay and keep weak braking, and each is non-hazardous.

His worked case: 50 km/h, a stationary obstacle 35 m ahead, a 0.8 s delay and 0.35 g of effective braking, against a nominal 0.4 s and 0.7 g.

- Longer delay only: margin about +9.84 m.
- Weaker braking only: about +1.3 m.
- Both: about -4.2 m.

## What the sweep found

The screening is deterministic enumeration, not random sampling: 11 speeds, 7 headways, 9 delays and 8 braking levels make 5,544 scenarios. Of them, 2,562 are jointly hazardous, and 209 (3.8% of the grid) are interaction-only.

He then re-ran those 209 with braking that builds up gradually (time constant 0.15 s). All stayed jointly hazardous, but only 120 stayed strictly interaction-only; the other 89 did not become safe, because at least one single-factor comparison turned hazardous too. The lesson he draws: keeping the joint hazard is not the same as keeping the interaction-only label.

Each retained case records its inputs, assumptions and all three margins, so another analyst can see why it was selected. Rearranging the same equation gives a maximum allowable delay for a given speed and braking, which becomes a candidate requirement traced to the verification evidence it needs.

## What is not claimed

The chaos part is a hypothesis: the joint condition crosses the boundary while each single control does not. The proposed experiments start in simulation, move to software- and hardware-in-the-loop only through explicit gates, and exclude public-road fault injection. They are proposed, not completed. The session abstract also mentions a 200,000-run Monte Carlo campaign and brake-actuator lag; the recorded talk presents the grid sweep and the brake build-up re-evaluation, so watch for what it actually shows. The speaker also says no independent adoption or measured benefit is claimed, and that other domains need their own model, not reused automotive thresholds.

## Who should watch

Anyone who builds fault-injection matrices for systems with a shared budget: latency, memory, error budgets, safety margins. The takeaway fits in a sentence from the close: "passing isolated checks does not establish that the combination passes." Skip it if you want field data; this is a method talk.

## Related Conf42 talks

- [Amit Singh Negi on autoscaling through a flash crowd](https://www.conf42.com/Chaos_Engineering_2026_Amit_Singh_Negi_autoscaling_crowd_brain) tests a system near its limits.
- [Akbar Dizaji on stacked Polly retries](https://www.conf42.com/Chaos_Engineering_2026_Akbar_Dizaji_net_pods_resilience) shows individually reasonable settings adding up to 22 seconds.
- [Kevin Brown on blast-radius experiments](https://www.conf42.com/Chaos_Engineering_2026_Kevin_Brown_blast_radius_experiment) covers designing the scope of a test.

[Watch Govardhan Reddy Kothinti's talk](https://www.conf42.com/Chaos_Engineering_2026_Govardhan_Reddy_Kothinti_autonomous_safety_failures)

## Watch the talk

[Chaos at the Edge Case: Interaction-Only Failures in Safety-Critical Autonomous Systems](https://www.conf42.com/Chaos_Engineering_2026_Govardhan_Reddy_Kothinti_autonomous_safety_failures) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
