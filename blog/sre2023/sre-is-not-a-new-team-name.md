# Renaming ops to SRE changes the door sign, not the work

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/sre2023/sre-is-not-a-new-team-name

In short: Ricardo Castro (FanDuel/Blip.pt) at Conf42 SRE 2023 on the anti-pattern of rebranding an operations team as SRE while tools and processes stay the same

Plenty of companies have an SRE team that used to be called Operations last quarter, and still does exactly what Operations did. Ricardo Castro, Founder & CTO at FanDuel/Blip.pt, spent his [Conf42 SRE 2023 talk](https://www.conf42.com/Site_Reliability_Engineering_2023_Ricardo_Castro_antipattern_roadblocks_rebranding_operations_team) on that anti-pattern: the rename that leaves the tools, processes and day-to-day interactions untouched. His fix starts with asking why you want SRE at all, before you pick a single tool.

It is a short, accessible talk, closer to a primer than a teardown, and a good one to send to a manager who has just ordered new business cards.

## How did we get here?

Castro opens with a quick history lap: TCP/IP in 1983, the web at CERN in 1989, the first big internet companies in the late 90s, cloud computing making massive scale available to everyone, and the term DevOps in 2009. Google, facing massive growth in 2003, handed Ben Treynor Sloss a production team, and his definition stuck: SRE is what happens when you ask a software engineer to design an operations team.

The principles he lists are the familiar ones from the book: embrace risk, define SLOs, eliminate toil, monitor, automate, own release engineering, and strive for simplicity. Then he names the culprit behind the hype and the confusion at once. The 2016 Site Reliability Engineering book and its companions gave everyone a view inside Google, but they hold so much material that most organizations struggle to adopt even part of it, or to translate Google's reality into their own.

## What makes something an anti-pattern?

He quotes his favourite definition: an anti-pattern is "a solution that initially looks like an attractive road lined with flowers, but further on leads into a maze filled with monsters." His example is the QWERTY layout. It was a sensible pattern for mechanical typewriters, where typing too fast jammed the type bars. We kept it for computers out of habit, and a pattern became an anti-pattern.

Rebranding ops as SRE fits the same mould, and Castro generalizes it to rebranding X to Y: agile and CI/CD have suffered the same treatment. The team gets a new name, maybe adopts Terraform, a configuration management tool or Kubernetes, and the daily work stays the same.

## How do you get out of it?

His remedies, in order:

- **Educate yourself.** Read the books, but also find out what other organizations tried, what worked for them and what didn't. "Google is an amazing technology company, but most of the things will not be applicable to our own reality," Castro said at Conf42 SRE 2023.
- **Start with why.** What problem is SRE supposed to fix? Adopting a methodology because someone else did is how the rename happens in the first place.
- **Apply Pareto.** 80% of the results come from 20% of the effort, so map a few SRE practices onto the problem you actually have.
- **Use the Eisenhower matrix.** Urgent and important gets done, urgent but unimportant gets delegated, neither gets dropped. The planning win is in the important-but-not-urgent quadrant, because that work turns urgent if you ignore it.
- **When in doubt, invest in observability.** You cannot define, measure or assess reliability with SLOs without the data, and the data is what lets you change a system with less risk.

## The rest of the rogues' gallery

He closes with the other SRE anti-patterns he covers in his other talks: missing observability, not assessing user satisfaction, poor incident management where teams put out one fire and move to the next without learning, the SRE hero who fixes everything alone, and poor automation.

## Who should watch

Engineering leaders about to stand up an SRE function, and engineers on a freshly renamed team wondering why nothing feels different. Experienced SREs will know the material; the value is in the framing, and in having a talk to point at.

## Related Conf42 talks

- Niladri Choudhuri on [SRE anti-patterns](https://www.conf42.com/Site_Reliability_Engineering_2022_Niladri_Choudhuri_sre_antipatterns) at Conf42 SRE 2022.
- Mandi Walls on [automation and toil](https://www.conf42.com/Site_Reliability_Engineering_2021_Mandi_Walls_automation_toil) at Conf42 SRE 2021.
- Julie Gunderson on [postmortems and a blameless culture](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture).

[Watch the talk on YouTube](https://youtu.be/0VHIgUMXwTw).

## Watch the talk

[Overcoming SRE Anti-Pattern Roadblocks: Rebranding the Operations Team](https://www.conf42.com/Site_Reliability_Engineering_2023_Ricardo_Castro_antipattern_roadblocks_rebranding_operations_team) at Conf42 Site Reliability Engineering 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
