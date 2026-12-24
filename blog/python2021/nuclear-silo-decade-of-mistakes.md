# A decade of mistakes, and the CEO who wanted servers in a nuclear silo

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/python2021/nuclear-silo-decade-of-mistakes

In short: Bojan Miletic (Softerrific) at Conf42 Python 2021 on ten years of career mistakes, from deleting production to a nuclear silo pitch, and the lessons

The best career advice often comes from someone who ran sudo rm -rf / on a production server and lived. At Conf42 Python 2021, [Bojan Miletic](https://www.conf42.com/Python_2021_Bojan_Miletic_server_nuclear_silo), CEO of Softerrific, told a decade of his own mistakes as anecdotes, from that midnight deletion to talking a blockchain CEO out of buying a decommissioned nuclear silo, with a plain lesson after each.

There is no code in this one. It's a story talk, and a funny one, about the non-technical things that sink technical projects.

## How do you learn Linux administration?

His way: in the middle of the night, deleting a directory with sudo privileges and a path that turned out to be the root of the disk. For a brief moment there was nothing on the hard drive and the site kept serving from memory. Then came a new server, all the requirements, the deployment, the permissions and a DNS switch, in one panicked sitting. "If you want to switch from Red Bull or coffee, I warmly recommend deleting production servers," Bojan Miletic said at Conf42 Python 2021.

The early-career hits keep coming: two or three weeks writing code in plain Notepad and uploading it over FTP straight to production (safe enough, he jokes, because the client was asleep in the USA), versioning by copying files with a timestamp until a YouTube video introduced him to version control, and discovering git branches roughly two years after that.

## Why do teams build the wrong thing?

His first startup was a search engine that returned listings in under 15 milliseconds and had no monetisation plan, which they noticed after a year and a half. His takeaway isn't a 50-page business plan, just knowing how the thing will make money before you build it. Staffing it with juniors led by him, at six months of experience, taught him that "Seniors are expensive, but they are less expensive than juniors."

The second startup, a social network, adds three more. Hype-driven tech: they picked MongoDB, and two years later most of his database code was turning it back into a relational model. His rule now is that in 95% of cases a relational database is perfectly fine, and if you do pick NoSQL, know why. Ship to users early: they spent a year and a half before anyone used it, then nobody did. And talk to your team: when he asked each of 15 people what they were building, he "got 15 different answers, myself included".

## How do you say no to a client?

Consulting brought the best stories. Clients skim a 20-page proposal for the price, so talk to them first and find out what they actually care about and fear; compete on price alone and someone will always be cheaper. One client wanted a three-dimensional video player; Bojan spent two weeks on it, and by the time he had a design the client had forgotten asking. Another client's friend said Python was no good because his company used Java, until Bojan asked to speak to the friend directly.

Then the title story. At the 2018 blockchain peak, the CEO of a client building a new blockchain wanted to move everything from AWS into a nuclear silo, which apparently sell decommissioned for about 800,000. Technical arguments about configuring AWS security went nowhere, so he switched to a metaphor: "using nuclear silos to secure your blockchain servers is the same thing as buying a dog and putting it next to your computer to ward off the hackers." It worked. The real problem, he notes, was that nobody was using the blockchain. Find product-market fit first, then solve its problems.

## Know your limits, and keep your evenings

He closes on limits. His teenage Flash website was five megabytes of unstoppable music that took 20 minutes to load on a friend's dial-up, and the only frontend he'll now admit to writing is a red CSS background. A no-fixed-hours experiment with a junior team ended in chaos and 12 to 14-hour days, so they went back to regular hours. His final point, made at a programming conference: personal life matters more than your programming skills.

## Who should watch

Junior developers who want the mistakes without paying for them, first-time founders and tech leads, and freelancers learning to handle clients. Senior engineers will laugh in recognition.

## Related Conf42 talks

- Mihailo Joksimovic on [fighting imposter syndrome](https://www.conf42.com/Python_2022_Mihailo_Joksimovic_fighting_imposter_syndrome) at Conf42 Python 2022.
- Matt Harrison on [consulting for introverted developers](https://www.conf42.com/Python_2023_Matt_Harrison_consulting_introverted_developers) at Conf42 Python 2023.
- Renato Losio on [mistakes and lessons from scaling](https://www.conf42.com/Database_DevOps_2026_Renato_Losio_mistakes_lessons_scaling) at Conf42 Database DevOps 2026.

[Watch the talk on YouTube](https://youtu.be/fHxHsfVUk8o).

## Watch the talk

[Don't put your server in a nuclear silo](https://www.conf42.com/Python_2021_Bojan_Miletic_server_nuclear_silo) at Conf42 Python 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
