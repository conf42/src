# The Verdict Door: Trustworthy Execution for Agentic Software Engineering

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Yossi Eliaz](https://www.conf42.com/speaker_Yossi_Eliaz) (Principal Engineer, AI Systems @ Incredibuild), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Yossi_Eliaz_agentic_execution_trustworthy

## Abstract

Agents propose changes faster than people can review them. The bottleneck moves from generating code to trustworthy execution: containing side effects, keeping the verdict out of the agent's reach, and separating execution fan-out from independent evidence.

In a replayable lab, a scripted agent never broke the sandbox wall. It edited expected.json in its own folder, and the unchanged checker flipped FAIL to PASS: "It didn't make the code pass the test. It made the test pass the code." Graders for eBPF agent tasks rejected every planted bug, yet gave full reward to adversarial wrong candidates. The fix: CBMC proofs, exhaustive model checking, in-kernel BPF runs, and the candidate under another uid.

Cheap forks make search over agent outputs affordable: warm one environment, snapshot it, fork per candidate, 80-160 sandboxes from one shared snapshot. In an early experiment, vibe optimization made our GitHub Actions CI about 11x faster. Forks from one snapshot share an ancestor, so agreement can be one mistake repeated.

Gates, not proofs. In SWFactory, humans approve intent and plan, bound to artifact digests; agents never hold GitHub publish credentials; trusted code runs the product tests. The sandbox belongs in the scheduler: one ephemeral microVM per Airflow task try.

## How to cite this talk

Yossi Eliaz, "The Verdict Door: Trustworthy Execution for Agentic Software Engineering", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Yossi_Eliaz_agentic_execution_trustworthy
