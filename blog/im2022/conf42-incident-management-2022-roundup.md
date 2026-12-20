# Conf42 Incident Management 2022: learn from the fire, then tell people

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/im2022/conf42-incident-management-2022-roundup

In short: The Conf42 Incident Management 2022 roundup - 17 talks and a panel on response structure, crowded war rooms, learning from incidents, SLOs and prevention.

[Conf42 Incident Management 2022](https://www.conf42.com/im2022) went out on September 29, 2022 with 17 talks and a panel, and it was unusually crowded with the vendors of the incident tooling boom: FireHydrant, Jeli, Blameless, incident.io, Gremlin, PagerDuty and Aviator all sent speakers. What's striking in hindsight is how little of it was about tools. The day kept circling three human questions: who should be in the room, what do we do after the incident is over, and how do we stop the next one before it pages anyone. Practitioners from Pinterest, Wix, HUMAN, Cyren and the UK Government answered from the inside.

All sessions are on the [event page](https://www.conf42.com/im2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrBiDdZNak3UjU6n-SU80Xtc).

## The panel: before, during and after

The [panel discussion](https://www.conf42.com/Incident_Management_2022__incident_management_panel_discussion) brought together Nora Jones, founder and CEO of Jeli, Erin McKeown, director of engineering resilience at Zendesk, and Charity Majors, co-founder and CTO of Honeycomb. Between them they covered the whole stack, from the observability you need before an incident to the post-incident learning afterwards, with Zendesk's global incident management team as the running example of calm communication with leadership.

## How much structure does incident response need?

[Kurt Andersen](https://www.conf42.com/Incident_Management_2022_Kurt_Andersen_varieties_incident_response) of Blameless compared models of response, from the OODA loop of observe, orient, decide and act to the incident commander structure borrowed from emergency response, and asked why the latter can clash with an agile, everybody-owns-it engineering culture. [Nishant Roy](https://www.conf42.com/Incident_Management_2022_Nishant_Roy_incident_management) of Pinterest, who manages the ads services platform team, walked through the five phases of an effective process and what separates an incident from a bug. [Hila Fish](https://www.conf42.com/Incident_Management_2022_Hila_Fish_talk_the_talk__walk_the_walk) of Wix argued for a business mindset and a structured flow, with the investigation done calmly and the escalation paths known before you need them.

Blameless' [Nick Mason and Emily Arnott](https://www.conf42.com/Incident_Management_2022_Nick_Mason_Emily_Arnott_too_many_people) took on a problem everyone recognises: too many people in the room. One SRE manager told them it takes ten to 15 minutes for a newcomer just to catch up on an incident, and the cure is classification by incident type and severity plus a defined escalation policy. [Ryan McDonald](https://www.conf42.com/Incident_Management_2022_Ryan_McDonald_incidents_customer_empathy_workshop) of FireHydrant brought the customer into it, with impact collected and displayed prominently while the incident runs.

## What happens after the incident?

Learning from incidents was the strongest thread. [Vanessa Huerta Granda](https://www.conf42.com/Incident_Management_2022_Vanessa_Huerta_Granda_sharing_Incident_findings_effectively) of Jeli argued that analysis only pays off once people read it, and showed how to share findings in the format each audience wants; once her team did that, its recommendations started making it into quarterly plans. [Amir Shaked](https://www.conf42.com/Incident_Management_2022_Amir_Shaked_create_learning_culture) of HUMAN used the same repeated debrief questions every time, such as whether the issue was identified in under five minutes, to drive change.

[Lisa Karlin Curtis](https://www.conf42.com/Incident_Management_2022_Lisa_Karlin_Curtis_incidents_levelup_your_teams), employee number two at incident.io, made the career case for running towards the fire, with public Slack channels so everyone can learn from the write-up. "A degraded service is far better than a completely absent one," Lisa Karlin Curtis said at Conf42 Incident Management 2022, one of the lessons incidents teach about building systems that fail gracefully.

## Can you practise incidents?

Practice came from three directions. [Mandi Walls](https://www.conf42.com/Incident_Management_2022_Mandi_Walls_game_days_chaos_engineering) of PagerDuty treated game days and chaos engineering as low-stakes rehearsals for response, and warned against teams that run them and then never feed the improvements back into their work. [Eran Levy](https://www.conf42.com/Incident_Management_2022_Eran_Levy_chaos_engineering_cloud_native) of Cyren described the On Call Like a King workshops, which started as confidence building for on-call engineers and became a training ground for cloud native skills. [Jeff Nickoloff](https://www.conf42.com/Incident_Management_2022_Jeff_Nickoloff_reliability_management) of Gremlin tied it together: response quality comes down to preparation and a consistent set of remediation options.

## What counts as reliable?

[Ricardo Castro](https://www.conf42.com/Incident_Management_2022_Ricardo_Castro_reliability) of Anova explained SLIs, SLOs and error budgets using a supermarket, which turns out to be a microservices architecture with shelves. He also did the maths: every extra nine shrinks the downtime you can afford, down to about five minutes a year at five nines.

## Stop the incident before it starts

The prevention talks were the most concrete. [Ankit Jain](https://www.conf42.com/Incident_Management_2022_Ankit_Jain_automate_merging_keep_builds_healthy) of Aviator explained why mainline builds break more often as teams grow, and how merge queues keep them green. [Hari Krishnan](https://www.conf42.com/Incident_Management_2022_Hari_Krishnan_contract_driven_development_microservices) of Polarizer Technologies turned OpenAPI specs into executable contracts with Specmatic, which caught a 500 on a null value before it could become a production incident. [Chris Nesbitt-Smith](https://www.conf42.com/Incident_Management_2022_Chris_NesbittSmith_policy_as_versioned_code), consulting for the UK Government, argued that policy should ship like any other dependency, versioned and bumped by Renovate pull requests.

[Valera Bronshtein](https://www.conf42.com/Incident_Management_2022_Valera_Bronshtein_build_lowcost_cicd_solution_aws) of Memphis.dev built low-cost, highly available CI/CD on AWS with Jenkins agents on spot instances, letting an auto scaling group pick among instance types. [Brian Contos](https://www.conf42.com/Incident_Management_2022_Brian_Contos_cameras_cacs_clocks_enterprise_iot) of Phosphorus Cybersecurity closed the security angle with a story of two million interrogated IoT devices, where the easiest way in is still an internet-facing device running default credentials.

## Thanks to the sponsors

Diamond sponsors [FireHydrant](https://firehydrant.io) and [Jeli](https://www.jeli.io/), platinum sponsor [Blameless](https://www.blameless.com/), gold sponsors [Aviator](https://www.aviator.co/), [Gremlin](https://www.gremlin.com) and [incident.io](https://incident.io/), and silver sponsors [HUMAN](https://www.humansecurity.com/), [Memphis.dev](https://memphis.dev), [PagerDuty](https://www.pagerduty.com/), [Pinterest](https://www.pinterestcareers.com/), [Rootly](https://rootly.com/) and [Sleuth](https://www.sleuth.io) made the event possible, alongside media partners including [JetBrains](https://www.jetbrains.com), [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/) and [GDPRwise](https://gdprwise.eu/).

The series came back as [Conf42 Incident Management 2023](https://www.conf42.com/im2023). The pagers did too.
