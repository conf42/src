# Citi runs production on one data centre for a day, every month

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/ce2024/citi-game-days-wheels-of-misfortune

In short: Charles Akl (Citi Bank) at Conf42 Chaos Engineering 2024 on monthly production game days, Wheels of Misfortune and the tools Citi's SRE team uses

Banks are not known for breaking things on purpose. At Conf42 Chaos Engineering 2024, Charles Akl, Head of NA SRE and NAM Core Production Management at Citi Bank, gives a quick tour of how his team does it anyway: a monthly production game day that fails over and runs the day out of a single data centre, a role-playing incident drill called Wheels of Misfortune, and a mix of Gremlin, Chaos Monkey and an in-house tool for the lower environments.

It is a short talk, an overview rather than a detailed walkthrough, and useful precisely because it shows what a regulated enterprise actually schedules, rather than what a conference slide says it should.

## Why is a bank doing chaos engineering at all?

Akl's team is turning its level 2 production support into an SRE team, and he treats chaos engineering as one of the core principles of that move. He uses the principlesofchaos.org definition, the discipline of experimenting on a system to build confidence that it can withstand turbulent conditions in production, and lists the payoff as promoting innovation, better partnership, better incident response, generated knowledge, and higher reliability and resilience as the customer experiences it.

## What does a production game day look like?

Once a month, on the Monday and Tuesday after the monthly release weekend, the team runs a production stress test of the NAM core ecosystem. They have written plenty of Ansible playbooks that, through an in-house tool, do a one-touch failover, and the business then runs the whole day out of a single data centre. The point is to find the threshold the ecosystem can tolerate. Results are measured automatically, and the team is working on automating the return to normal too.

A chaos backlog feeds the experiments: top incidents, new components being deployed, big design changes, and requests from teams.

## What is a Wheel of Misfortune?

"Wheels of misfortune is a very fun exercise," Charles Akl said at Conf42 Chaos Engineering 2024. It is a role-play of an emergency with nothing touching production. People from incident management, problem management, product, SRE and performance meet every couple of weeks for 30 minutes to pick topics (usually past major outages, sometimes cybersecurity), and once a quarter they run and record a full exercise.

The roles are borrowed from tabletop games. A game master, an experienced engineer who knows how the services interact, describes how the player learns about the breakage: an alert, or a message from the contact centre or a manager. The volunteer player says what they would do, which dashboards to open, which diagnostic commands to run, which playbooks to read. Non-player characters interact with the player as the scenario unfolds, the audience stays quiet unless called in, and hints come out if the player gets stuck. The debrief explains the backstory. The payoff is practice at elevated stress levels, a check on whether architecture diagrams are up to date, and a shorter mean time to mitigate.

## Which tools does Citi use below production?

- **Gremlin**, the SaaS platform, on legacy physical JVMs on Linux servers. A typical run: 100 transactions per second over a 30-minute window, measure average response time, then launch a high CPU attack at the ten-minute mark and watch what happens to I/O and everything else. This runs quarterly, and the team is integrating Gremlin with OpenShift to attack pods.
- **Chaos Monkey**, which he calls one of his favourite tools, to terminate instances at random, for example in OpenShift namespaces, and measure what happens to other layers and to the customer.
- **Ape Army**, an in-house platform that brings down random services, pods and network links while load is injected, then checks that no messages or trades were lost.
- **Manual tests**: edit a YAML file, change a Java service's configuration to disable a component, or restart a service and watch.

The attack menu is the familiar one: resource attacks (CPU, memory, I/O), state attacks (shutdown, process killer, time travel) and network attacks (latency, packet loss, black-holing connectivity). Outside production the team also shuts down core services, a major database or a core mainframe component, and asks the questions that matter in banking: did the user get the right message, and was their data still there?

## Who should watch?

SRE leads in financial services or any regulated shop looking for a realistic chaos calendar, and anyone who wants to borrow the Wheel of Misfortune format for incident training. Expect a fast overview with no demos.

## Related Conf42 talks

- Jay Hankins (Salesforce) on [chaos engineering and service ownership at enterprise scale](https://www.conf42.com/Chaos_Engineering_2024_Jay_Hankins_service_ownership_enterprise), at the same event.
- Kyle Shelton (Toyota) on [implementing chaos engineering in a risk-averse culture](https://www.conf42.com/Chaos_Engineering_2024_Kyle_Shelton_risk_averse_culture), at the same event.
- Rain Leander on [a Gremlin chaos experiment against CockroachDB](https://www.conf42.com/Chaos_Engineering_2022_Rain_Leander_when_gremlins_play_with_cockroaches_a_chaos_experiment) at Conf42 Chaos Engineering 2022.

[Watch Charles Akl's talk](https://www.conf42.com/Chaos_Engineering_2024_Charles_Akl_citi_bank)

[Watch the talk on YouTube](https://youtu.be/WdpWdyGtLdY).

## Watch the talk

[Chaos Engineering at Citi Bank](https://www.conf42.com/Chaos_Engineering_2024_Charles_Akl_citi_bank) at Conf42 Chaos Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
