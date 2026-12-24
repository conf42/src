# A 99% accurate policy can fail every time it matters

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/chaos2026/the-experience-gap-for-agents

In short: Kaan Ozdogru (Wayve) at Conf42 Chaos Engineering 2026 on the experience gap, why imitation breaks in closed loops, and how world models give agents imagined experience.

A policy that gets 990 of 990 routine decisions right and 0 of 10 rare, critical ones is 99 percent accurate and fails every time it matters. At Conf42 Chaos Engineering 2026, Kaan Ozdogru, who works on machine learning at the London autonomous-driving company Wayve, used that toy evaluation to frame the experience gap and to argue for teaching agents with imagined experience.

## Horses, deer and sheep

Kaan opens with three clips: a line of horses crossing a central London junction, deer near a snowy residential road in Japan, a flock of sheep with the shepherd alongside. Ordinary for locals, but each is a corner of the world a driving model "may barely have seen". The experience gap is the difference between the experience available for learning and the situations an autonomous system has to handle. He splits it into two questions: coverage (has the agent seen anything similar?) and consequences (does it understand how its own actions change the situation?). The same holds for digital agents that use tools.

## Why more data doesn't close it

More ordinary driving improves ordinary driving, and the combinations of geometry, weather, visibility and other road users grow combinatorially. Expert demonstrations carry a further paradox: good drivers avoid mistakes, so the data contains few recoveries. And a recording only shows what happened after the action taken, not what would have happened otherwise. He then separates open-loop prediction from closed-loop control: small deviations that look almost correct on recorded data accumulate on the road, until the model must recover from a state its own behaviour created.

Two shortcuts show how a network cheats its loss:

- **The copycat problem:** about 99 percent of driving is uneventful, so copying the previous action scores well and the model learns not to react.
- **Causal confusion:** the policy learns to brake when it sees brake lights instead of braking for the obstacle that made the driver stop.

## From imitation to imagination

An action-conditioned world model takes the current state plus a candidate action and predicts a possible next state. Feed that back into the policy and you get a closed-loop rollout: a hypothetical trajectory. That allows matched pairs (the pedestrian waits in case A, steps out in case B, our vehicle keeps its previous action) which catch copycat behaviour, plus interventions on the agent itself.

Evidence he cites: at Wayve, with the in-house world model GAIA-3 they perturb scenes into safety-critical situations, and model comparisons made there translated to comparisons on the real road. In robotics, policies fine-tuned with reinforcement learning in imagination outperformed behavioural cloning alone, on two tasks at small scale. He is careful: "maybe not a general guarantee".

## Where imagination fails

A learned world model "is not the world". Videos can look convincing with the wrong physics, errors accumulate over long rollouts, and a policy trained inside an imperfect simulator can exploit its inaccuracies. For digital agents the world model may be a learned model of tool responses, or simply a sandbox running the real app. The loop he leaves: observe real behaviour, generate the missing experience, train and evaluate in a sandbox, validate in reality, and evaluate whole trajectories (goal, constraints, irreversible mistakes, recovery).

## Who should watch

ML engineers building agents that act in the world, and anyone designing evals for them. It's the most research-flavoured talk of the day, and unusually honest about limits. For a hands-on counterpart, try [Akshay Sharma's benchmark of agent fixes](https://www.conf42.com/Chaos_Engineering_2026_Akshay_Sharma_agents_pipelines_monitors) or [Nishant Kumar Thakur and Aishwarya Mathuria's blast-radius experiment](https://www.conf42.com/Chaos_Engineering_2026_Nishant_Kumar_Thakur_Aishwarya_Mathuria_agent_subagents_radius).

[Watch Kaan's talk](https://www.conf42.com/Chaos_Engineering_2026_Kaan_Ozdogru_agents_experience_imagination), or see the [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026) event page.

[Watch the talk on YouTube](https://youtu.be/-KHT4YU_bJo).

## Watch the talk

[The Experience Gap: Teaching AI to Act in a World It Has Never Seen](https://www.conf42.com/Chaos_Engineering_2026_Kaan_Ozdogru_agents_experience_imagination) at Conf42 Chaos Engineering 2026.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
