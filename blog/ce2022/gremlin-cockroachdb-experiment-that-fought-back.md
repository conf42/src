# The chaos experiment that broke before the chaos started

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/ce2022/gremlin-cockroachdb-experiment-that-fought-back

In short: Rain Leander (Cockroach Labs) at Conf42 Chaos Engineering 2022 on trying to run Gremlin against CockroachDB, and what the failed setup taught

Sometimes the first chaos you meet is your own setup. At Conf42 Chaos Engineering 2022, Rain Leander, Developer Advocate at Cockroach Labs, set out to point Gremlin's fault injection at CockroachDB and report what broke. What broke first was the lab: serverless, Docker, macOS and AWS each blocked the experiment in a different way, and the talk is an honest account of that.

A fair warning, then. The abstract promises a series of Gremlin experiments helping CockroachDB evolve; the talk itself is about getting to the starting line, with full disclosure up front that it's about failure, mistakes and lessons learned. Seen as that, it's a short, useful field report.

## Two ways people arrive at chaos engineering

Rain Leander opens with a distinction worth keeping. Some people come to chaos engineering out of curiosity and want to try the tools on projects they have. Others arrive after a catastrophic production event and want checks so it never happens again. This experiment came from the first camp; anyone in the second is invited to watch at one and a half speed and go and play with their own environment.

## Four attempts at a test bed

The starting point was a Medium post on hardening CockroachDB with Gremlin: three Ubuntu instances in an AWS VPC, the open-source CockroachDB and a free Gremlin account. The plan was to keep it cheaper and simpler, on a laptop and on familiar platforms rather than AWS. In order:

- **CockroachDB Serverless.** Great for a developer who wants to point an app at a database and stop thinking about sharding or replication, but there's no way to give Gremlin the access it needs, since its agent requires its own team key and identification, as any API would.
- **Self-hosted CockroachDB in Docker on a Mac.** Gremlin doesn't support macOS, so Gremlin went into Docker too. Getting the CockroachDB containers and the Gremlin containers to see each other proved beyond the speaker's Docker experience, and one CockroachDB node kept failing whatever resources it was given.
- **Kubernetes on minikube.** That fixed the failing node, for reasons the talk admits it can't explain.
- **AWS, as in the original post.** Three instances and a CockroachDB install later, Rain Leander said at Conf42 Chaos Engineering 2022 that "It was an incredibly painful 6 hours of my life", and the deadline for the conference had arrived.

The serverless lesson is the one with legs beyond this talk: the more a managed service hides its infrastructure, the fewer handles a host-level chaos agent has to grab.

## If the plan fails, keep the goal

The lessons are short and motivational: if the plan doesn't work, change the plan, not the goal; winners fail until they succeed; fall down seven times, get up eight. The quotable version is "If the plan doesn't work, change the plan, not the goal."

There's also a candid engineering one: the unexplained Docker node failure might be an older open-source version, a resource limit, or the setup itself, and finding out is on the to-do list. Admitting Docker turned out to be harder than expected is the sort of thing most conference talks edit out.

## What were the next steps?

The plan from there: try Netlify, Vercel or Heroku with a small app such as a leaderboard (Netlify and Gremlin had a brand-new relationship but no documentation yet), try other tools such as Chaos Toolkit, Jepsen or Litmus, find someone who knows Docker well enough to make the containers talk, and ask the Conf42 audience for help, which the talk does directly.

## Who should watch

People starting out with chaos engineering who want reassurance that tooling friction is normal, and anyone choosing a platform for a chaos lab. If you want a demonstration of Gremlin attacks on CockroachDB, this isn't it; it's a brief, good-humoured story of what stood in the way.

## Related Conf42 talks

- Sakshyam Shah on [steady states and developing hypotheses](https://www.conf42.com/Chaos_Engineering_2022_Sakshyam_Shah_steady_states_developing_hypotheses), from the same event.
- Andrew Pruski on [chaos engineering for SQL Server](https://www.conf42.com/Chaos_Engineering_2020_Andrew_Pruski_sql_server) at Conf42 Chaos Engineering 2020.
- Russ Miles on [how to be wrong](https://www.conf42.com/Chaos_Engineering_2020_Russ_Miles_how_to_be_wrong) at Conf42 Chaos Engineering 2020.

[Watch Rain Leander's talk](https://www.conf42.com/Chaos_Engineering_2022_Rain_Leander_when_gremlins_play_with_cockroaches_a_chaos_experiment)

[Watch the talk on YouTube](https://youtu.be/8H7fI7RF-3M).

## Watch the talk

[When Gremlins Play with Cockroaches: A Chaos Experiment](https://www.conf42.com/Chaos_Engineering_2022_Rain_Leander_when_gremlins_play_with_cockroaches_a_chaos_experiment) at Conf42 Chaos Engineering 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
