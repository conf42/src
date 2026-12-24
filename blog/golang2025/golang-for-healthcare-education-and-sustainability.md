# Go in healthcare, education and sustainability projects

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/golang-for-healthcare-education-and-sustainability

In short: Satish Puram of Deloitte at Conf42 Golang 2025 on Go-based systems for telemedicine, learning platforms and energy monitoring, and what made them land.

Most Go talks are about latency and throughput. At [Conf42 Golang 2025](https://www.conf42.com/golang2025), [Satish Puram](https://www.conf42.com/Golang_2025_Satish_Puram_healthcare_sustainability_impact) of Deloitte, a specialist leader with 22 years of consulting experience in digital and financial transformation, pointed the same qualities at a different target: telemedicine platforms, learning management systems and energy monitoring, where uptime and concurrency translate into patients seen and classrooms that keep working.

It's a consultant's-eye view built on outcome metrics, with no code. Its real value is the second half, on why these projects succeed or stall.

## Telemedicine under a pandemic load

Puram's healthcare story is about scale arriving overnight. Before the pandemic, he said, telemedicine adoption sat around 8%, with large urban and rural gaps. When COVID-19 hit, platforms had to grow capacity within weeks. In his account, Go-based telemedicine infrastructure now reaches most previously underserved communities, kept 99.8% uptime while handling three times pre-pandemic patient volumes, and rural adoption has caught up with urban rates. He also credited Go-powered EHR implementations with reducing clinician burnout through better care coordination and real-time clinical data exchange.

## Learning platforms that stay up during exams

For education he described learning management systems with 99.7% uptime even at peak usage, more efficient teacher workflows, automated grading that shortens feedback cycles, and accessibility features: real-time translation across 47 languages and screen reader integration that increased participation among students with disabilities. The shared thread with healthcare is that the users most likely to give up on a slow or flaky system are the ones the project exists to reach.

## Concurrency for energy and supply chain monitoring

The sustainability section uses Go's concurrency model for energy management: track consumption with millisecond precision, let ML spot inefficiency patterns, and allocate resources automatically. Puram reported these systems finding 15-20% of previously undetected energy waste. He also described Go-based supply chain platforms with blockchain-backed records that improved end-to-end visibility and sped up supplier onboarding.

All the figures in the talk come from consulting engagements and are presented without methodology, so read them as case-study claims.

## What made the projects work

This part generalises beyond Go:

- **Agile delivery**: fast prototyping and short feedback loops to validate assumptions early.
- **User-centred design**: field testing with the actual beneficiaries, not proxies.
- **Cross-functional teams**: developers working directly with clinicians, educators and sustainability specialists.
- **Data governance**: privacy frameworks and data quality controls from the start.

On challenges, he named legacy integration (API-first design and phased migration), organisational change (training and transparent communication) and technical complexity (breaking problems into manageable services with good documentation).

## Who should watch

Engineers and leads working on public-interest, health or education projects who want examples of where Go shows up outside infrastructure tooling, and anyone making the case for a cross-functional team. If you want implementation detail, this is a talk about outcomes, not code.

## Related Conf42 talks

- [API-Led Healthcare Transformation](https://www.conf42.com/Cloud_Native_2025_Venugopal_Reddy_Depa_api_healthcare_interoperability) by Venugopal Reddy Depa at Conf42 Cloud Native 2025, on healthcare interoperability through APIs.
- [AI-Driven Disassembly for a Circular Economy](https://www.conf42.com/Machine_Learning_2024_Lav_Kumar_revolutionizing_sustainability_circular) by Lav Kumar at Conf42 Machine Learning 2024, another angle on tech for sustainability.
- [Go from Zero to Hero: Learning Go when you don't know how to code](https://www.conf42.com/Golang_2021_Miriah_Peterson_from_zero_to_hero_learning_go) by Miriah Peterson at Conf42 Golang 2021, for the education side of Go itself.

[Watch Satish Puram's talk](https://www.conf42.com/Golang_2025_Satish_Puram_healthcare_sustainability_impact) or the [YouTube recording](https://youtu.be/6-d6LoSMWwk).

## Watch the talk

[Leveraging Golang Expertise to Drive Transformative Social Impact in Healthcare, Education, and Sustainability](https://www.conf42.com/Golang_2025_Satish_Puram_healthcare_sustainability_impact) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
