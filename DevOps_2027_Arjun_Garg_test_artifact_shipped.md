# Did CI Test the Artifact You Shipped?

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Arjun Garg](https://www.conf42.com/speaker_Arjun_Garg) (Senior Staff Engineer @ Intuit), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Arjun_Garg_test_artifact_shipped

## Abstract

CI passes on a release candidate built at a specific commit. A later job rebuilds the same commit with a different generated configuration and deploys the new package under the same release label. The dashboard still shows green.

In this talk I’ll build both packages locally, show how a commit-based gate accepts the rebuild, and make the promotion step check the package’s SHA-256 digest against the result of the required test suite. We’ll try the same artifact, different bytes, a missing test result, the wrong suite, and a recorded failure.

Attendees will leave with a small test matrix and a release design that makes it possible to answer a concrete question during an incident: which exact package passed the tests?

## How to cite this talk

Arjun Garg, "Did CI Test the Artifact You Shipped?", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Arjun_Garg_test_artifact_shipped
