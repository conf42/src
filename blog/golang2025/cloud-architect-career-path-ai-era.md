# From software engineer to principal cloud architect, with AI in the mix

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/cloud-architect-career-path-ai-era

In short: Amlan Ghosh at Conf42 Golang 2025 on the skills ladder behind a principal cloud architect role, plus healthcare and retail migrations with AI.

Amlan Ghosh has spent over two decades in software engineering, and at Conf42 Golang 2025 he laid out the route he took from writing enterprise applications to working as a principal cloud architect. The talk mixes a career map with two case studies, a regional healthcare system and a retail omnichannel platform, where cloud migration and machine learning arrived together.

Fair warning for the Go crowd: there is no Go in it. This is a cloud architecture and career talk that happened to land on the Golang track.

## The skills stack is built like a skyscraper

Amlan's central image is a building that needs a deep foundation before it can go up. His layers, from the base:

- **Hands-on coding.** He started by building real applications on AWS: EC2, S3, Lambda, Step Functions, RDS.
- **Infrastructure as code.** CloudFormation and Terraform to stand infrastructure up from code instead of consoles.
- **Performance and cost.** Designing solutions that scale and stay cheap enough to keep running.
- **Security and compliance.** Zero trust architecture and governance.
- **AI integration.** Deploying ML services and custom models on top of everything else.

The order matters. His point is that architects who skip the hands-on floor end up drawing diagrams nobody can build, and the AI layer sits on top of all the boring ones.

## Healthcare: growth that the old EHR could not take

The first case study is a regional healthcare organisation whose patient numbers grew by 200% while its legacy electronic health record system choked. Any move had to satisfy HIPAA and GDPR, including data crossing borders. The answer was a secured hybrid cloud with end-to-end encryption and granular access control, plus machine learning modules for clinical decision support and predictive analytics for resource planning.

## Retail: one inventory instead of two

The retail case had siloed inventory, so online and in-store channels disagreed on prices and stock. The fix was a unified AWS data platform on microservices with event-driven synchronisation of inventory, ML forecasting for replenishment and behavioural personalisation. The reported results: 28% higher conversion, 45% fewer stock-outs and a 3x return on investment within 18 months.

Across his engagements Amlan also cites a 42% reduction in infrastructure cost and 68% faster time to market, which he attributes mostly to not waiting for hardware procurement.

## A four-phase migration you can actually reuse

The most practical slide is the migration method: assess (catalogue workloads, find what is broken, prioritise), plan (timeline, tools, compliance strategy), migrate (start with a pilot workload, then data, applications and security settings, then validate), and optimise (performance tuning, cost management, automation). Nothing exotic, which is the point: most failed migrations skipped the first box.

## Career advice, minus the fluff

He closes with what worked for him: specialise in areas in demand (serverless, Kubernetes, ML on cloud), keep a portfolio of real projects, contribute to open source, get the professional-level cloud certifications, and speak and write in public. Plus one habit worth stealing: explain your architecture in terms of return on investment, because that is the language the budget speaks.

## Who should watch

Engineers a few years in who are wondering what the architect track actually requires. Senior architects will recognise most of it; the two case studies are a handy template for selling a migration internally.

## Related Conf42 talks

- [Himaja Sabbineni on the convergence of cloud architecture and API integration](https://www.conf42.com/Python_2025_Himaja_Sabbineni_performance_cloud_architecture).
- [Ryan Guest on a cloud architecture for embracing failover](https://www.conf42.com/Chaos_Engineering_2021_Ryan_Guest_cloud_architecture_embracing_failover).
- [Lauren Hayward Schaefer on levelling up a technical career by writing](https://www.conf42.com/Python_2023_Lauren_Hayward_Schaefer_level_up_technical_career_writing).

[Watch Amlan Ghosh's talk](https://www.conf42.com/Golang_2025_Amlan_Ghosh_cloud_ai_data)

[Watch the talk on YouTube](https://youtu.be/Edq7xfNQWHA).

## Watch the talk

[Architecting Cloud Success: Data-Driven Strategies for the AI Age](https://www.conf42.com/Golang_2025_Amlan_Ghosh_cloud_ai_data) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
