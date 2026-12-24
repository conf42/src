# Kill the CISO in your next drill, then see who signs off

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/devsecops2024/kill-the-ciso-in-your-next-drill

In short: Ilan Finkelstein (Owndata) and Pieter VanIperen (Own Company) at Conf42 DevSecOps 2024 on random, unscripted DR, IR and BCP exercises

If your last disaster recovery exercise ended with everyone feeling good, it failed. That is the line Ilan Finkelstein, Principal Security Architect at Owndata, and Pieter VanIperen, CISO at Own Company, keep returning to in their Conf42 DevSecOps 2024 talk. Their recipe for DR, incident response (IR) and business continuity (BCP) exercises: random events, no known ending, people who did not write the plan, and at least one key person missing (dead, in the scenario) from the start.

The title is the scenario. Pieter is the CISO, and in their drills he does not make it.

## What makes a drill worth running?

They list eight qualities: clear purpose, well defined, authentic, interesting, exciting, unpredictable, inclusive and automated. A few deserve detail:

- **Clear purpose** means a clear outcome (what are we more prepared for?), not a scripted beginning and end.
- **Well defined** means fair game and out of bounds are spelled out. The rule gets repeated three times in a row: "Don't include production."
- **Authentic** but flexible. The US military has a plan for a zombie apocalypse not because zombies are coming but because the exercise exposes real gaps.
- **Inclusive** means removing the usual cast. One old rule they cite: "if you wrote the BCP or the DR plan, you're not in the exercise." Juniors who have never led an incident should get the chance.
- **Automated** means scripted events that unfold without the organiser at the keyboard, though they admit dice and envelopes work too.

## How do you simulate a black swan?

You cannot predict the one-in-a-million event; if you could, it would not be one. Their trick follows from the definition: black swans are understood in hindsight because you can see the seven or eight factors that combined. So create seven or eight random factors, let them interact, and see where you land. Sometimes it is a vanilla scenario (someone kicked out a cord), sometimes something truly new. COVID and the CrowdStrike outage are their reference points.

Randomness also means treating it like a real disaster: shifts, food breaks, tired people, and an organiser who does not know when or how it ends. Tell the room it could last one hour or twelve, and the Slack-checking stops quickly.

## How do you get management to say yes?

Pulling half the ops team, three quarters of security, plus legal, finance and product into one room for eight hours is a hard ask. Their statistics help: continuity breaks cost $137 to $16,000 per minute, nine in ten businesses have an outage each quarter, 30% of organisations permanently lose data, ransomware gangs collected $1.1 billion in 2023, and 72.7% of organisations faced ransomware attacks that year.

Pieter's better argument is local: find your own last outage, ask product and sales what it cost, multiply by the minutes. He also asks for data loss in every scenario, because data loss always ends in revenue loss.

## Who else should be in the room?

Legal, finance, the C-suite, physical security, marketing and PR. If a simulation involves fewer than two of those groups, they argue, it is not simulating anything serious. This is where removing the CISO pays off: plans assume the people who sign off on a statement are available, and nobody knows who the backups are.

"if you walk away feeling good, you're not doing it right," Pieter VanIperen said at Conf42 DevSecOps 2024. The goal is to leave with a knot in your stomach, review the misses without blame, and come back better.

## Related Conf42 talks

- Mandi Walls on [game days and chaos engineering](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) at Conf42 Incident Management 2022.
- Kyle Shelton on [disaster recovery preparedness](https://www.conf42.com/Chaos_Engineering_2022_Kyle_Shelton_disaster_recovery_preparedness) at Conf42 Chaos Engineering 2022.
- Kurt Andersen on [the varieties of incident response](https://www.conf42.com/Incident_Management_2022_Kurt_Andersen_varieties_incident_response) at Conf42 Incident Management 2022.

[Watch Ilan Finkelstein and Pieter VanIperen's talk](https://www.conf42.com/DevSecOps_2024_Ilan_Finkelstein_Pieter_VanIperen_ciso_dead_what)

[Watch the talk on YouTube](https://youtu.be/h-XbEtPWnfE).

## Watch the talk

[The CISO is Dead, Now What ?](https://www.conf42.com/DevSecOps_2024_Ilan_Finkelstein_Pieter_VanIperen_ciso_dead_what) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
