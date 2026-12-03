# The Experience Gap: Teaching AI to Act in a World It Has Never Seen

A talk at [Conf42 Chaos Engineering 2026](https://www.conf42.com/chaos2026) by [Kaan Ozdogru](https://www.conf42.com/speaker_Kaan_Ozdogru) (ML @ Wayve). Page: https://www.conf42.com/Chaos_Engineering_2026_Kaan_Ozdogru_agents_experience_imagination

## Abstract

Horses crossing a road in central London. A deer that bolts across a snowy lane. A whole flock of sheep, with the shepherd still walking beside the road. An autonomous agent meets situations like these with almost no experience of them, and that is where it fails.

This talk is about that experience gap. A toy evaluation shows the problem: a policy that gets 990 of 990 routine decisions right and 0 of 10 rare, critical ones is 99% accurate, and it fails every time it matters. More recorded data does not fix this. Rare events are expensive to observe, expert demonstrations rarely contain recovery attempts, and passive observation cannot show what would have happened otherwise.

We look at why imitation breaks in a closed loop: small errors push the agent into states it has never seen, it learns shortcuts in place of causes, and it averages two valid actions into a wrong one.

Then we move from imitation to imagination. A world model predicts the next state from the current state and a candidate action, so a policy can be trained and tested on counterfactuals and imagined rollouts. We go through what the evidence shows so far, in driving evaluation and in real-robot training, and where imagination goes wrong: plausible but false futures, errors that add up over long rollouts, and policies that exploit the simulator.

The same gap appears in agentic AI, where actions change the state of external systems. The talk ends with a loop you can use there: observe real behaviour, generate the missing experience, train and evaluate in a sandbox, and validate in reality.
