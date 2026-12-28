# Bounded autonomy: 291 bot pull requests, zero merges without a person

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Christian Dahn](https://www.conf42.com/speaker_Christian_Dahn) (Founder, bumbleflies @ bumbleflies UG (haftungsbeschränkt)), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Christian_Dahn_autonomy_bot_merges

## Abstract

Everyone can wire an agent into a pipeline. Few can answer the question an auditor asks next: who is allowed to merge? Over three and a half months, a fleet of five AI agents opened 291 pull requests into the end-to-end test tooling that guards a regulated legal-tech platform. Not one of those merges happened without a person, and not because a policy said so: a pre-tool hook refuses the command.

This talk is about the pipeline that makes that true. Dry runs against live data that write nothing. Feature switches stored as reviewed git commits instead of container environment variables. A four-layer release ladder from sandbox to production. A reporting contract that stops a bot claiming a test it silently skipped. And four failures, each with the guard that came out of it.

## How to cite this talk

Christian Dahn, "Bounded autonomy: 291 bot pull requests, zero merges without a person", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Christian_Dahn_autonomy_bot_merges
