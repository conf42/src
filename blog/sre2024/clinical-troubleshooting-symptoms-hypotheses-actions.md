# Run your incident call like a ward round with three columns in a doc

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/sre2024/clinical-troubleshooting-symptoms-hypotheses-actions

In short: Dan Slimmon (D2E) at Conf42 SRE 2024 on clinical troubleshooting, a symptoms-hypotheses-actions loop for faster collaborative diagnosis

The fix for a chaotic incident call is a shared doc with three headings. Dan Slimmon, Managing Partner at D2E, spent his Conf42 SRE 2024 talk on clinical troubleshooting, the method he built over 16 years and thousands of production issues (previously at HashiCorp and Etsy): list the symptoms, brainstorm hypotheses, pick actions that rule hypotheses out, repeat. His promise is shorter and less stressful incidents, and the demo makes a good case for it.

"Clinical troubleshooting is a scientific procedure for collaborative diagnosis," Slimmon said at Conf42 SRE 2024. As the name suggests, it borrows from how a team of doctors works a difficult case.

## What does a bad incident call look like?

Slimmon tells it as two timelines of the same outage. The flower service's throughput drops by 40% mid business day, from about 1,000 to about 600 pollen tokens per second. Barb, an SRE who knows a little about the service, gets paged and starts building a house of cards in her head: graphs, error messages, source code, half-baked theories.

Alice from another team joins and offers help. Barb, not ready to explain things she hasn't explained to herself, asks her to sit tight. Then the honeybee service starts erroring, Alice wanders off to look at that, and the call splits into two independent investigations. Seth, their grand-boss, arrives firing questions about customer impact and the plan. Support joins with customer reports. Two more developers join and need context. Twenty minutes in, there is still no plan, and everyone who arrives has to interrupt Barb to find out what's going on. Anyone who has carried a pager will recognise every beat.

## The same outage, with a structured diagnosis

In the second timeline, Barb answers Alice by opening a shared doc with headings for symptoms, hypotheses and actions, and putting it on screen. Two symptoms go in: throughput dropped, and latency dropped at the same moment. Barb's first hypothesis is that flower crashes on certain slow requests that then never get logged, which would explain both. Two actions get explicit owners: check the kernel logs for crashes, and read the flower service's readme.

The readme gives Alice a second hypothesis: an upstream client is sending less traffic, so the over-provisioned service answers the rest faster. The honeybee page becomes a symptom rather than a distraction and suggests a third: connections being dropped at the TCP level, perhaps by the Nginx proxy in front of flower. Then a rule-out action pays off. Comparing graphs shows honeybee's error rate growing linearly before flower's throughput fell, so honeybee is earlier in the causal chain, and hypotheses one and three are dead.

When Seth arrives this time, most of his answers are already on screen, so he lurks. Support's customer reports go on the symptom list, and they go back to updating the status page. The call's bandwidth stays with the people diagnosing.

## What makes a good symptom, and a good hypothesis?

The tips section is where the talk earns its keep.

**Symptoms** are statements of fact about observed behaviour, as quantitative as possible, with no supposition. The flower service throughput dropped by about 40% at a given time is a good symptom: numbers on two dimensions and no theory attached. The flower service is dropping requests is a bad one, because it smuggles in a hypothesis; in the example, flower wasn't dropping anything.

**Hypotheses** must explain one or more symptoms and be falsifiable: you should be able to imagine an action that would prove them wrong. A downstream service is bottlenecked, so less traffic reaches flower qualifies. The flower service is crashing doesn't: depending on your stack you may never be able to prove it isn't, and it doesn't say why throughput and latency would fall. "It's really all about ruling things out, not proving things," he said, and he admits that is a mental shift.

**Actions** come in three kinds. Rule-out actions eliminate hypotheses and move you towards a diagnosis. Research actions, like reading the readme, rule nothing out but generate new symptoms and hypotheses. The best are diagnostic interventions: clearing honeybee's cache when you suspect a bad cached object either fixes the incident or kills that hypothesis, so you win both ways.

He adds two facilitation habits. Assemble the most diverse group you can (specialists from different parts of the stack, support, solutions engineers), because more perspectives produce more hypotheses. And keep pulling the conversation back to the doc, filing what people say under the right heading.

## Who should watch

Every on-call engineer and incident commander, especially on teams where incidents become a single hero's monologue. It's a short, story-driven talk, and you can use the method on your next page without asking anyone's permission.

## Related Conf42 talks

- Ivan Merrill on [incident response: let's do science instead](https://www.conf42.com/Platform_Engineering_2023_Ivan_Merrill_incident_response_lets_do_science_instead).
- Maria Ashby on [a troubleshooting workflow, demystified](https://www.conf42.com/Kube_Native_2023_Maria_Ashby_troubleshooting_demystified_workflow).
- Pravar Agrawal on [debugging cluster issues as an on-call SRE](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Pravar_Agrawal_debugging_cluster_oncall), from the same event.

[Watch Dan Slimmon's talk](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Dan_Slimmon_clinical_troubleshooting_diagnose)

[Watch the talk on YouTube](https://youtu.be/ImMph1w04ho).

## Watch the talk

[Clinical troubleshooting: diagnose production issues with scientific precision](https://www.conf42.com/Site_Reliability_Engineering_SRE_2024_Dan_Slimmon_clinical_troubleshooting_diagnose) at Conf42 Site Reliability Engineering (SRE) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
