# Keeping a MongoDB Fork in Sync at Scale: Building an AI-Assisted Merge Workflow

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Pawel Lebioda](https://www.conf42.com/speaker_Pawel_Lebioda) (Software Engineer @ Percona), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Pawel_Lebioda_mongodb_fork_merge

## Abstract

"Keeping a production fork of MongoDB up to date means dealing with around 25 to 30 upstream commits every day, or roughly 10,000 a year. Merge conflicts often involve complex C++ internals, and even when a merge looks successful, CI can reveal subtle changes in behaviour. A single merge cycle can take days of engineering time.

To make this process more manageable, we built mergai, a command-line tool that uses Claude as an AI agent, with GitHub Actions orchestrating the workflow.

In this talk, I'll walk through what happens from the moment an upstream commit is picked up to the point where a pull request is ready for review. We'll look at how the agent resolves merge conflicts, reads build and test logs, diagnoses CI failures and generates fixes.

I'll also cover the security model and explain where human review remains necessary, especially when dealing with changes to a production database.

Although our use case comes from maintaining a MongoDB fork, the same approach can be applied to other large codebases where repetitive integration work takes up a significant amount of developers' time."

## How to cite this talk

Pawel Lebioda, "Keeping a MongoDB Fork in Sync at Scale: Building an AI-Assisted Merge Workflow", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Pawel_Lebioda_mongodb_fork_merge
