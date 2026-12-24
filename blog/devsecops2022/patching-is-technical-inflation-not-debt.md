# Constant patching isn't technical debt, it's technical inflation

Conf42 Blog, 2026-12-20. https://www.conf42.com/blog/devsecops2022/patching-is-technical-inflation-not-debt

In short: Giulio Vian (Unum) at Conf42 DevSecOps 2022 on why continuous updates aren't technical debt, and what rebuilding production every day takes

Nobody chose to depend on a library that got a critical CVE last Tuesday, so calling the cleanup "technical debt" blames the wrong people. At Conf42 DevSecOps 2022, Giulio Vian, Principal DevOps Engineer at Unum, argues that the constant stream of patches is a different phenomenon, closer to inflation than to debt, and that naming it properly changes how you plan, budget and automate.

It's a short, sharp talk: some data on how often each layer of your stack changes, an argument about words, and the engineering consequences.

## How often does your stack actually change?

Vian splits any runtime environment into three layers, each with its own patch stream: the operating system, the application stack or runtime, and the libraries. He went through public release histories to measure them. Average days between patches, from his slides:

| Layer | Platform | Patched every (avg.) |
|---|---|---|
| OS | Alpine | 52.2 days |
| OS | Ubuntu / Amazon Linux | about 22 days |
| Runtime | Chrome | 14 days |
| Runtime | Node.js / Go | 25-26 days |
| Runtime | MongoDB / .NET | 5-6 weeks |
| Runtime | Java | 12 weeks |

Windows Server gets the monthly Patch Tuesday. MongoDB is there as a stand-in for all the databases, caches and queues a modern application leans on. Libraries are the fastest-growing layer: citing Sonatype, he shows open source repositories recording 50%, 70% and even 90% more downloads from 2020 to 2021, and JavaScript applications pulling in hundreds of libraries where Java or .NET use tens. Average it all out and something in your stack needs patching roughly every day. Traditional monthly patching no longer keeps up.

## Why isn't that technical debt?

Debt has three ingredients, he says: will (you chose to borrow), principal (a known amount) and interest (growing cost as time passes). Ward Cunningham's technical debt fits all three. A team knowingly takes a cheaper, suboptimal design, has an estimate for both paths, and pays more the longer it waits to refactor.

A patched base image has none of that. Nobody decided to take it on, there's no principal, and no new domain knowledge or user feedback is involved; it's adaptation to the environment. So he borrows (pun intended, as he puts it) from economics instead. Depreciation captures software losing value over time, but it's an accounting schedule disconnected from outside events. Technical inflation does capture them: something outside your control erodes the value of what you built, with high-inflation periods (a new attack technique, a technology leap) and calm ones. Or call it what finance already understands: higher operational costs to keep the lights on.

As Vian said at Conf42 DevSecOps 2022, "Perfectly working software weakens over time and need continuous maintenance." His slide puts the conclusion more bluntly: we must rebuild production frequently, and it is not our fault.

## What does continuous update look like in practice?

He defines continuous update as the need to update a system frequently independent of source code changes, which makes it neither continuous delivery nor continuous deployment. Architecture decides who carries it. A monolith on a VM lets operations patch the OS and runtime while developers only rebuild for library changes. A microservice in a container image bundles all four layers, so every patch anywhere means rebuilding and redeploying the image. He calls that an interesting downside of containers, and of immutable infrastructure in general.

Rebuilding everything every day is the simple answer and it doesn't scale to an enterprise portfolio. The smarter version needs a bill of materials on steroids, with reverse indexes: from library to binaries (an SCA tool), OS API to binaries (SAST), binary to pipelines (the artifact store) and pipeline to repos. Then automatically update every reference, whether `pom.xml`, `.csproj`, `package.json`, Dockerfile base images, Ansible, Puppet or Chef, Terraform, CloudFormation or ARM templates, and kick off the pipelines.

## The flip side

Automating this exposes new problems. Think Log4j: you can't approve 100 pipelines one at a time, so you need an expedited approval process covering every impacted component. You need a test harness strong enough to trust a patch without a human. A single library upgrade across a large Java estate can start a build storm, hundreds of builds queued for hours, followed by simultaneous deployments that spike disk, network and CPU in production. Every rebuild also produces new images, and image technology isn't yet optimised for frequent small changes. His hopeful note: memory-safe languages such as Rust may mean fewer security patches in a few years.

## Who should watch

Engineering managers who have to justify patching work to the business, and platform teams designing SBOM-driven rebuild automation. The vocabulary alone is worth having for the next budget meeting.

## Related Conf42 talks

- Ciara Carey on [making SBOMs actionable](https://www.conf42.com/DevSecOps_2022_Ciara_Carey_software_bill_of_materials_sboms_actionable) at the same event.
- Joseph Hejderup on [static analysis for dependency tools](https://www.conf42.com/DevSecOps_2022_Joseph_Hejderup_going_beyond_metadata_adopting_static_analysis_dependency_tools) at the same event.
- Marek Najmajer and Aleksander Baranowski on [risk assessment beyond the SBOM](https://www.conf42.com/DevSecOps_2023_Marek_Najmajer_Aleksander_Baranowski_beyond_sbom_risk_assessment) at Conf42 DevSecOps 2023.

[Watch Giulio Vian's talk](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update)

[Watch the talk on YouTube](https://youtu.be/bE9tpLYmKhk).

## Watch the talk

[Is Technical Debt the right metaphor for Continuous Update?](https://www.conf42.com/DevSecOps_2022_Giulio_Vian_technical_debt_right_metaphor_continuous_update) at Conf42 DevSecOps 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
