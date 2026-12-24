# A new CISO's first 90 days, measured, assessed and planned

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/golang2021/ciso-first-90-days-map

In short: Gordon Rudd (Stone Creek Coaching) at Conf42 Golang 2021 on a CISO's first 90 days, using a measure-assess-plan loop

The CISO job is not the rock star job people imagine; most days you are underwater and slightly behind the curve. At [Conf42 Golang 2021](https://www.conf42.com/Golang_2021_Gordon_Rudd_306090dayplan_careerdevelopment_ciso_career_mapping_ciocareermapping_cyberse), Gordon Rudd of Stone Creek Coaching, who has coached CISOs, CTOs and CIOs for 15 years, gives would-be and new security chiefs one loop to run on: measure what is in place, assess the gap, plan the work and work the plan. He calls it MAP.

Fair warning for a Go audience: this is a leadership and career talk with only a short Go aside. It is dense, opinionated and practical, and it reads like a checklist from someone who has sat through a lot of board meetings.

## Start by deciding what kind of CISO you are

Before mapping the organisation, map yourself. He splits the role three ways: the technically oriented, hands-on CISO who is often a one-person band; the policy-oriented business information security officer who stays at the C-level; and the strategically oriented one who looks ahead at new things. Then comes what he calls an agonizing self-appraisal, SMART goals with dates on them, and an accountability partner or coach. Not your boss, he adds, because the boss rarely has an ear for why you're late.

He also lists nine things to watch constantly, from the tone from the top and GRC to employee ownership, solving problems without buying new tech, and automating everything you can.

## What the first 90 days should cover

The 30-60-90 day plan should already exist before day one; you brought it to the interview, and it doubles as a way to find out what your manager expects. Then you measure: strategic and tactical plans, budget, policy and procedure analysis, managed and unmanaged assets, vulnerability assessment processes, staff skills, access controls. You learn the change management process and where security fits into it. You check compliance (NYDFS, CCPA, GDPR) and the backup plan, which in a ransomware incident will either save you or kill you. Then you write a corporate information protection plan and walk it up through management until the board blesses it.

## The habits he puts numbers on

The useful bits are the specific rules of thumb:

- **Behavioural analytics take time.** Learning what normal network traffic looks like takes six to nine months, and he sees many AI installs taking nine to twelve months before the false positives are worked out. If a salesperson promises less, look at them funny.
- **Scan in slices.** Turn a vulnerability scanner on the whole network at once and users will think the network is down. Scan a different small segment every day.
- **Train five days every three months**, and train two people for every job: two is one and one is none.
- **Re-justify technology every 18 months**: is your firewall vendor still the best answer?
- **Know your burn rate**, what the security program costs per day or month, and what the organisation gets for it.
- **Ask the CFO what a material loss is.** One answered 25,000; five years later the same question got 300,000. Risk appetite moves.

## Communicate, or the board will guess

Boards may get 700 to 1,000 pages to read before each meeting, so set a predictable reporting cadence instead of flooding them: monthly to the committees that meet monthly, quarterly to the audit committee, an annual summary for the board. Each report covers the asset inventory, threat, vulnerability and patch status, risk assessments and upcoming contract changes, with at least one slide per security domain and a written document behind it. "don't be afraid to communicate because if you don't communicate they're going to speculate," Gordon Rudd said at Conf42 Golang 2021.

His Spectre and Meltdown story shows why. Patches existed, but in his tests they would have made production servers so slow users would think they were down, so he went to the board and explained why they would rely on perimeter defences and behavioural analytics instead.

## Build unicorns, don't hire them

On hiring he is blunt: the unicorn employee wants too much money and leaves the moment someone offers 20% to 25% more. "Stop looking for the unicorn. Start building your team," he said. A simple skills matrix (person, role, skills, current and ideal capability, development action) plus certifications that match your framework do the job. He calls the CISSP the usual cert, citing a figure of almost 69% of CISOs holding it.

The Go moment comes in the log aggregation section: friends in forensics told him they were moving from Python to Go because it is quicker to learn and does the same work in fewer lines.

## Who should watch

Senior engineers eyeing a security leadership role, and new CISOs who want a checklist for the first quarter. If you came for Go code, this is not that talk.

## Related Conf42 talks

- Gordon Rudd on [cybersecurity scalability and sustainability for CISOs](https://www.conf42.com/Python_2021_Gordon_Rudd_cybersecurity_scalability_sustainability_ciso) at Conf42 Python 2021.
- Ilan Finkelstein and Pieter VanIperen on [whether the CISO role is dead](https://www.conf42.com/DevSecOps_2024_Ilan_Finkelstein_Pieter_VanIperen_ciso_dead_what) at Conf42 DevSecOps 2024.
- Namkat Cedrick on [his career journey](https://www.conf42.com/Golang_2025_Namkat_Cedrick_career_experience_journey) at Conf42 Golang 2025.

[Watch the talk on YouTube](https://youtu.be/jQOxsvdyx04).

## Watch the talk

[Every CISO’s First 90 Days on the Job](https://www.conf42.com/Golang_2021_Gordon_Rudd_306090dayplan_careerdevelopment_ciso_career_mapping_ciocareermapping_cyberse) at Conf42 Golang 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
