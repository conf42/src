# Learning Vi at 16 and Tivoli by accident still paid off

Conf42 Blog, 2026-12-17. https://www.conf42.com/blog/devops2024/no-such-thing-poor-tech-choice

In short: Leon Adato (Kentik) at Conf42 DevOps 2024 on why 35 years of dead-end tools, bad bets and outages still paid off in his tech career

An 80-hour WordPerfect certification sounds like the worst use of a week anyone in IT ever made. At Conf42 DevOps 2024, [Leon Adato](https://www.conf42.com/DevOps_2024_Leon_Adato_poor_tech_choices), Principal Technical Evangelist at Kentik, argued it was not, and neither were most of his other dead ends. His claim after 35 years in tech, about 25 of them in monitoring and observability: there is no such thing as a poor technical choice, because the lessons travel even when the tool doesn't.

He calls it an oyster talk, an idea borrowed from parenting educator Barbara Coloroso. Half an hour is too short to teach anything, so the best he can do is irritate you. "Now, when an oyster becomes irritated, it does one of two things. It either creates a pearl or it dies," Leon Adato said at Conf42 DevOps 2024.

## OK, a few choices really are bad

He hedges almost immediately. No backups is bad. Thinking replicas, mirrors or RAID are backups is bad. Moving fast and breaking things belongs in test, and you do have a test environment, right? Trying to do it all yourself is bad. And Oracle, he suggests, is a bad choice for literally anything, which will land well or badly depending on your employer.

## Every dead end left a tool behind

The core of the talk is a string of stories where a seemingly wasted effort paid off later:

- **Vi on the Cleveland Freenet.** As a teenager on the free community BBS, he picked Vi as his editor more or less at random. Years later a grumpy Unix admin needed to train someone from desktop support on a new system and warned that first they'd have to learn this weird editor nobody gets. Adato already knew it, and got the job, which was learning BIND 8.
- **WordPerfect's reveal codes.** That 80-hour certification test (taking it, not studying for it) taught him how hidden formatting codes work, so HTML took him about 15 minutes to grasp.
- **A newsletter nobody read.** He typed tech-magazine snippets into web pages on a server the Unix admin set up for him, then learned enough Perl to automate it. Nobody read the pages. When he was later out of work, building websites faster than most people put food on the table.
- **Tivoli.** His first monitoring tool, a multi-million-dollar suite that was, in his words, a gang of Perl scripts in a trench coat feeding a CORBA backend. It crashed and corrupted itself whenever he nested groups more than three levels deep, which turned out to be the object database's containment limit. Three weekends of rebuilds taught him to understand a tool's architecture and pedigree before trusting it.

## The career move that went wrong

The work on Tivoli got him noticed at Nestlé, which moved his family to Switzerland in September 2000 for a global monitoring project covering 250,000 systems in 5,000 locations. Roughly six months later the dot-com bubble burst, the project was sent home, and he was without steady work for 18 months. The lessons there were not technical: humility, mental health, his worth beyond a paycheck, and who his friends were.

## Two outages, one firing: what was the difference?

The sharpest operational story is one he watched rather than caused. Two Sev 1 incidents, one week apart, both caused by a configuration change in production. One person was walked out the door; the other got a stern talking-to. The one who stayed flagged the failure immediately, owned it, and stayed through the fix bringing coffee and pizza. The one who left tried to bury it. "There's always a log file," he said. His rule: there should be no expectation of perfection, but there should be one of decency.

He has his own entry in that file: an alert tweak that opened 772 tickets twice in 15 minutes. The help desk made him close all 1,544 by hand and would not let him use the mass-close function. Years later, as a DevRel advocate for that vendor, he pushed for a warning screen before that kind of change, and got one.

## How do you choose when every option might be wrong?

Kubernetes or not, AWS or Azure or GCP or all three, buy a monitoring tool or build it: the choices are paralysing. He leans on Seth Godin's answer to technical FOMO, that the thing you have now is worth working with rather than waiting for the next one. His closing point is that even his misspent youth (talking too much, obsessive note-taking, years of theatre) turned out to be job training for developer relations, because "it was never about the tech."

He made the talk open source on GitHub so anyone can submit their own version to a conference CFP.

## Who should watch

Anyone mid-career wondering whether the last five years on a now-dead stack were wasted, and engineers who need the blameless-but-accountable incident story for their next team meeting. Pure storytelling, very funny, zero YAML.

## Related Conf42 talks

- Andrew Murphy on [Zeno and Stoicism for tech leaders](https://www.conf42.com/DevOps_2024_Andrew_Murphy_athens__algorithms__zeno__tech_leader) at Conf42 DevOps 2024.
- Julie Gunderson on [blameless postmortems and continuous learning](https://www.conf42.com/Chaos_Engineering_2021_Julie_Gunderson_postmortem_continuous_learning_blameless_culture) at Conf42 Chaos Engineering 2021.
- Leonid Yankulin on [actionable alerts](https://www.conf42.com/Observability_2024_Leonid_Yankulin_actionable_alerts_fix) at Conf42 Observability 2024.

[Watch the talk on YouTube](https://youtu.be/pP9yZZrHqUI).

## Watch the talk

[Looking Back at a Lifetime of Poor Tech Choices](https://www.conf42.com/DevOps_2024_Leon_Adato_poor_tech_choices) at Conf42 DevOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
