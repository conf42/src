# From zero GitHub stars to 17,000, the ShardingSphere way

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/open-source-community-shardingsphere-lessons

In short: Trista Pan (SphereEx) at Conf42 DevOps 2023 on growing an open source community, from project value and docs to a contributor path

Apache ShardingSphere started with zero stars on GitHub. By the time Trista Pan, Co-Founder and CTO of SphereEx, spoke at Conf42 DevOps 2023, it had more than 17,000 stars, more than 400 contributors and a commercial company built on top of it. Her talk is a practical playbook for getting an open source project there: be genuinely useful, invest in the boring assets, and give people a visible path from user to committer.

Pan is an Apache Member, an Apache Incubator mentor and on the ShardingSphere PMC, so most of the advice comes through the lens of the Apache Software Foundation.

## What does a healthy community look like?

She starts by defining the target before the tactics. A healthy, active open source community scores well on code quality, a clear license and copyright, documentation and articles, a place for people to discuss and report issues, and above all people: users, evangelists, contributors and committers. A project maintained by one person is not a community, however good the code.

ShardingSphere is her worked example. It turns a monolithic database such as MySQL or PostgreSQL into a distributed one, adding features like automatic data encryption and decryption, SQL audit and auto scaling on Kubernetes. Beyond the GitHub numbers, it has many releases, GitHub Actions guarding quality and an Apache license that companies are comfortable with.

## Start with the value

The first question is whether the project solves real problems for many people, because usefulness is what brings users and, eventually, monetisation. ShardingSphere's usefulness in the database space is what let SphereEx exist. Value also has to keep up with trends: she points to established Apache Java projects working out how to move onto Kubernetes. Projects that stop evolving and lose their maintainers end up in the Apache Attic, frozen.

## The kernel and the shell

She splits project assets into two layers.

- **The kernel** is the infrastructure: code hosting, CI/CD, tests, license and copyright, and an issue and feedback platform. She recommends GitHub for the templates and Actions marketplace, with the caveat that this is not a pitch. Language choice matters too; a niche language shrinks the pool of potential contributors.
- **The shell** is what lets others understand the project: user documentation, articles, a code of conduct, milestones and plans. ShardingSphere spent three years building its documentation base.

The part people forget is community documentation: how to get involved, how to raise a first pull request, which areas a newcomer can own. "So you need to pave the way for your contributors to come here," Pan said at Conf42 DevOps 2023.

## Give contributors a path

The Apache Way she cites is community over code, earned authority and open communication. In practice: discuss in the open rather than in small private groups, and make the ladder visible, from user to contributor to committer to PMC member, voted on by the PMC. Recognition and swag matter, because everyone needs positive feedback. Her best case study is one of SphereEx's own: a developer who started as a contributor, was voted onto the PMC for his work, and was then hired by SphereEx as a developer manager.

Outside the project, she pushes promotion: social media, Slack, blogs, long-form articles, a book, conference talks. Her articles led Delivery Hero's Korea branch to adopt ShardingSphere in production, and JD.com used it with MySQL to build a sharded system, a case MySQL itself published.

Her closing advice is patience: "be patient with the progress", keep doing the routine work, and let it compound.

## Who should watch

Maintainers of a young project who want more than drive-by users, and developer relations people at open source companies. Note that the abstract also promises career advice for women in tech and fundraising tips; the recorded talk sticks to community building.

## Related Conf42 talks

- Trista Pan again, on [sharding and scaling out databases on Kubernetes](https://www.conf42.com/Cloud_Native_2023_Trista_Pan_automatically_shard_scaleout_databases_kubernetes) at Conf42 Cloud Native 2023.
- Floor Drees on [sustainable open source](https://www.conf42.com/DevSecOps_2022_Floor_Drees_sustainable_open_source) at Conf42 DevSecOps 2022.
- Prithvi Raj on [community tales from chaos engineering](https://www.conf42.com/Cloud_Native_2025_Prithvi_Raj_community_tales_future) at Conf42 Cloud Native 2025.

[Watch Trista Pan's talk](https://www.conf42.com/DevOps_2023_Trista_Pan_n_tips_growing_healthy_community_open_source_project)

[Watch the talk on YouTube](https://youtu.be/M_apOzweCgg).

## Watch the talk

[N tips for growing a healthy and active community around your open source project](https://www.conf42.com/DevOps_2023_Trista_Pan_n_tips_growing_healthy_community_open_source_project) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
