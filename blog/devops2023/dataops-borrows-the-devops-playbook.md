# DataOps is the old dev-versus-ops wall, rebuilt between data and infra teams

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/dataops-borrows-the-devops-playbook

In short: Antoni Ivanov (VMware) at Conf42 DevOps 2023 on DataOps with Versatile Data Kit, letting infra teams set policy while data teams just deploy

Data engineering has rebuilt the wall that DevOps spent a decade tearing down, only this time it stands between data teams and infrastructure teams. At Conf42 DevOps 2023, Antoni Ivanov, Staff engineer at VMware, argued that DataOps should borrow DevOps' lessons rather than reinvent them, and showed how the open source Versatile Data Kit (VDK) splits the work: data people write and deploy jobs, infra people encode their best practices as plugins that apply to every job.

It is a short talk, a concept introduction rather than a hands-on demo, but the framing is clear.

## Why do data projects fail so often?

Ivanov opens with the gap: we are nowhere near as efficient at shipping data projects as software. He cites industry studies that put the share of data and AI projects that never reach production at somewhere between 60 and 80 percent. DataOps promises to fix that, and its goal is about the only thing its proponents agree on: the most efficient creation of business value from data. How to get there is still contested.

## Two heroes with conflicting goals

His diagnosis is the same tension DevOps addressed twenty or thirty years ago, with different job titles.

- **Infrastructure and operations teams** know how to provision containers, virtual machines, networks, Spark and Kafka clusters, and CI/CD. They understand performance details such as big files for Kafka versus small files for HDFS. They optimise for reliability, availability and security.
- **Data teams** (data engineers, scientists, analysts, analytics and ML engineers) hold the domain knowledge: how to join datasets, report numbers and build predictive models. They optimise for agility, because a business that cannot get data fast enough stops using data.

Put those goals side by side and you get a wall of conflict and blurred lines of responsibility: operations debugging data engineering work, and data engineers provisioning infrastructure. Inefficient operations on one side, stalled development on the other.

The lesson he takes from DevOps is the slogan on the wall of every data mesh talk. Antoni Ivanov said at Conf42 DevOps 2023 that "we need to start treating data as a product", not a side effect produced somewhere between the source and the report.

## How does Versatile Data Kit split the work?

VDK has two halves, each automating and abstracting one journey.

- **The Data SDK** automates the data journey: a library for extracting, transforming and loading data in SQL and Python, with a plugin framework so others can extend it. Infra teams who know, for instance, that you cannot send very large messages into Kafka can write a plugin that checks the data before it is ever sent.
- **The Control Service** automates the DevOps cycle: data jobs are created, deployed and managed in a runtime environment on a schedule or manually, with automatic versioning and deployment behind a REST API.

The example on the data side is a lineage plugin. Because plugins can intercept every SQL query sent to the database, even when a job runs locally during development, an infra team can collect lineage information across all jobs without the data team changing a line.

On the DevOps side, the plan, code, build, test, release and deploy steps collapse into one click or one CLI deploy command for the data team. Operators extend the process by swapping the job builder image at install time (`helm install --set job-builder=my-job-builder-image`), for example to add standard system tests or to strip execution privileges so no job can run arbitrary files.

## Who should watch

Platform and infrastructure engineers supporting data teams, and data engineering leads who keep getting pulled into infrastructure work. It is a framing talk with a project pitch, so expect concepts and a few code snippets rather than a live build.

## Related Conf42 talks

- Agita Jaunzeme on [DataOps best practices and data mesh](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh) at the same event.
- Jorge Loaiciga Rodriguez on [DataOps challenges on the lakehouse](https://www.conf42.com/DevOps_2025_Jorge_LoaicigaRodriguez_dataops_lakehouse_challenges) at Conf42 DevOps 2025.
- Ismael Hommani and Charles-Alban Benezech on [data mesh](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) at Conf42 Cloud Native 2023.

[Watch Antoni Ivanov's talk](https://www.conf42.com/DevOps_2023_Antoni_Ivanov_dataops_aas)

[Watch the talk on YouTube](https://youtu.be/UjJ4ox9lLqo).

## Watch the talk

[DataOps as a Service](https://www.conf42.com/DevOps_2023_Antoni_Ivanov_dataops_aas) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
