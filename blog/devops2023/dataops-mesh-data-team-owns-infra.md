# DataOps plus data mesh, or the data team that owns its infra

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devops2023/dataops-mesh-data-team-owns-infra

In short: Agita Jaunzeme (VMware) at Conf42 DevOps 2023 on combining DataOps and data mesh so domain teams own pipelines and infrastructure

On her first day as a junior DevOps engineer, Agita Jaunzeme was handed seven to ten printed pages of manual deployment steps and told, at 6pm, that they had to be run four more times that day. Three months later she had automated every step. At Conf42 DevOps 2023, Jaunzeme, community manager for VMware's open source Versatile Data Kit (VDK) and a former DevOps engineer, takes that lesson to data teams: combine DataOps with data mesh so that the people who own the data also own the pipelines and the infrastructure, and the dependencies between teams disappear.

She says up front that the talk is beginner friendly, aimed at DevOps engineers curious about data and data engineers curious about DevOps.

## What DevOps taught her

Two things, from two projects. The first was automation. After that long evening repeating the paper checklist, she started scripting it, from copying files and renaming folders up to editing the code, until the deployment could run around 280 times in 2 hours with nothing left for her to do. Her takeaway, as she said at Conf42 DevOps 2023: "if something can be written on paper, it can be definitely automated."

The second was collaboration. On a large Chef infrastructure automation project in Germany, she commuted weekly from Latvia, because everyone doing any kind of automation sat in the same room. When something broke, they fixed it together on the spot. That proximity, physical or virtual, is the part she carries into data mesh.

## What does DataOps change?

DataOps is the data engineering equivalent of DevOps: speed up data deployments while improving quality, with pipelines and jobs that run automatically instead of hand-run data work. It reduces dependencies between data teams and infrastructure teams, but does not remove them. In her ideal, "data pipelines and infrastructure are built and maintained by the same people", which she admits is not always the case.

She notes that the community has not agreed on a DataOps lifecycle and offers her own: plan, code, orchestrate, test, deploy, execute, monitor and feedback. She maps it onto VDK as an example:

- **Code**: data jobs in Python and SQL, interchangeably, whose steps run in the alphanumeric order of their file names. `vdk run` executes the whole pipeline locally.
- **Orchestrate and deploy**: code goes to Git, and VDK's control service sets up the infrastructure and schedules the jobs on Kubernetes, through staging to production.
- **Monitor**: failing jobs send an alert to a configured email address with the job name and error type, including whether it is a user, configuration or platform error.

## Where does data mesh fit?

Data mesh, introduced by Zhamak Dehghani in 2019, is a platform architecture built on domain ownership, self-service and data as a product: each business domain builds and maintains its own pipelines. On its own, it still leaves domain owners waiting on whoever runs orchestration, testing and CI/CD. Hence her DataOps mesh: data mesh supplies governance, self-service, data as a product and domain ownership; DataOps supplies CI/CD, testing, observability and orchestration. If the domain team owns all of it, there is nobody left to wait for. VDK supports this with team ownership on every data job, plus shared templates and plugins.

## What could go wrong?

She names two risks honestly. Skills: one person would need domain knowledge, data engineering and DevOps all at once. Her team's answer is tooling that lowers the bar to basic Python and SQL, plus the DevOps habit of learning new tools every week. Trust: management may not want domain teams to hold full power over infrastructure, with the risk of accidental deletion that comes with it. Rules and guardrails help, but she leaves that question open.

## Who should watch

Data engineers who keep filing tickets with an infrastructure team, and DevOps engineers moving into data platforms. It is a conceptual overview with one tool as the worked example, and it ends with a polite request to star VDK on GitHub.

## Related Conf42 talks

- Antoni Ivanov on [DataOps as a service](https://www.conf42.com/DevOps_2023_Antoni_Ivanov_dataops_aas) at Conf42 DevOps 2023.
- Ismael Hommani and Charles-Alban Benezech on [what a data mesh actually is](https://www.conf42.com/Cloud_Native_2023_Ismael_Hommani_CharlesAlban_Benezech_data_mesh) at Conf42 Cloud Native 2023.
- Jorge Loaiciga-Rodriguez on [DataOps for the data lakehouse](https://www.conf42.com/DevOps_2025_Jorge_LoaicigaRodriguez_dataops_lakehouse_challenges) at Conf42 DevOps 2025.

[Watch Agita Jaunzeme's talk](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh)

[Watch the talk on YouTube](https://youtu.be/vfnTNV1KeF0).

## Watch the talk

[DevOps best practices for DataOps Mesh](https://www.conf42.com/DevOps_2023_Agita_Jaunzeme_best_practices_dataops_mesh) at Conf42 DevOps 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
