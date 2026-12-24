# The tester who found the root cause was missing logs, not bugs

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/sre2021/tester-brings-observability-to-the-team

In short: Parveen Khan (ThoughtWorks) at Conf42 Site Reliability Engineering 2021 on how a tester pushed her team from Ctrl+F in Notepad++ to observability

A board full of tickets marked blocked is usually read as a complex product. Parveen Khan, Senior QA Consultant at ThoughtWorks, read it as a team that couldn't see inside its own system. At Conf42 Site Reliability Engineering 2021 she tells how, as the tester on a microservices invoicing product, she went looking for observability, built a proof of concept with open source tools, and moved the team from no visibility to centralized, structured, queryable logs. Her takeaway for testers: the problem is yours too, even if nobody files it under testing.

This is an introduction to observability, told through one team's story. If you already run traces in production, the value is in the tester's angle.

## Why do you slow down on a foggy road?

She opens with an analogy borrowed from another speaker. On a foggy road you slow down, not because you're a bad driver or the car is slow, but because you can't see. Pilots fly through clouds because they have instruments. Microservices and distributed systems are faster cars: simpler to develop piece by piece, but when you distribute a system you also distribute the places where it can go wrong. Observability is the instrument panel.

## What did no visibility look like?

The team she joined was new, on an automated invoice system built as microservices. Production issues arrived daily. Developers spent days or weeks investigating, couldn't find the cause or even the location, and marked tickets as blocked. A conversation with a developer was her light-bulb moment: the product wasn't the problem, the lack of visibility was.

They did have logs, written with NLog, but stored separately per service. The only way to read them was to open them in Notepad++, one tab per service, and search with Ctrl+F. "Can you imagine?" she asks, and anyone who has done incident response from a text editor can. Her fix list follows directly: centralize the logs, and make them searchable by structuring them.

## Logs, metrics, traces, and the questions they answer

The middle of the talk is a clear primer. A log is a message with a timestamp and a payload. Metrics are numbers over time, at system level (memory used by a process), application level (requests per second, an API's error rate) or business level (how long a user takes to log in). They aggregate well but can't tell you which customer hit the problem at a given moment. Traces can: a trace follows one request end to end, which makes it the most valuable signal when debugging.

Parveen Khan said at Conf42 Site Reliability Engineering 2021: "So trace is kind of like telling you a story which gives more low level details."

With that data in place you can ask questions such as why something is broken, which services yours depends on and which depend on yours, what went wrong in a release, or why performance degraded over a quarter. And like DevOps, she argues, observability is a culture and mindset change rather than a set of tools.

## What's in it for testers?

Plenty, in her experience. Browser devtools only show so much when something looks wrong in the UI; observability tools let a tester follow the request under the hood and put that evidence in the bug ticket, which saves developers time. Exploring logs, metrics and traces also teaches how the system communicates, and testers are well placed to spot where more instrumentation is needed. It supports testing in production too, so teams shift right as well as left.

She cites a tweet making the point that good debugging and good exploratory testing are often indistinguishable; developers just call it debugging.

## A proof of concept, not a finished migration

She is honest about the ending. When she left the team, they weren't at full observability, but they had taken the first steps: structured, centralized logs that could be queried, with next steps planned. The route there was her own: reading, trying tools, building a proof of concept with open source tools and presenting it to the team, instead of deciding it wasn't a testing problem.

## Who should watch

Testers and QA engineers on distributed systems who rely on the UI and the API alone, and team leads wondering whether observability belongs only to ops. It is a gentle first talk on the subject, not a tooling comparison.

## Related Conf42 talks

- Dave McAllister on [the Murphy's laws of observability](https://www.conf42.com/Site_Reliability_Engineering_2021_Dave_McAllister_murphys_law_observability), from the same event.
- Hari Krishnan on [shift-left performance testing](https://www.conf42.com/Site_Reliability_Engineering_2021_Hari_Krishnan_shift_left_performance_testing), also at Conf42 Site Reliability Engineering 2021.
- Narmatha Bala on [building confidence with observability practices](https://www.conf42.com/Chaos_Engineering_2022_Narmatha_Bala_observability_confidence_observability_practices).

[Watch Parveen Khan's talk](https://www.conf42.com/Site_Reliability_Engineering_2021_Parveen_Khan_peek_into_observability_testers_lens)

[Watch the talk on YouTube](https://youtu.be/nQxd9CrmXo4).

## Watch the talk

[Peek into Observability from testers lens](https://www.conf42.com/Site_Reliability_Engineering_2021_Parveen_Khan_peek_into_observability_testers_lens) at Conf42 Site Reliability Engineering 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
