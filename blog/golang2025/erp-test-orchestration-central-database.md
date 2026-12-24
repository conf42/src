# ERP testing breaks at the seams between modules, so orchestrate those

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/erp-test-orchestration-central-database

In short: Sridhar Dachepelly of Dell Technologies at Conf42 Golang 2025 on orchestrating per-module ERP test suites through one engine and a shared results database.

An ERP system is finance, HR, inventory, supply chain and a pile of in-house apps pretending to be one product, and most of its bugs live where those modules hand data to each other. At Conf42 Golang 2025, Sridhar Dachepelly, Senior Principal Software Engineer at Dell Technologies, argued that the fix is not one more test framework but an orchestration layer that runs every team's existing suites in business order and records the results in one place.

This is an architecture and process talk rather than a Go code walkthrough. It is most useful to anyone who has tried to run an end-to-end ERP regression across teams that each picked their own tools.

## The problem: every module tests itself, nobody tests the flow

Sridhar sets the scene with his own environment: an ERP made of dozens of modules, each with several test teams, each team with its own automation style, its own framework and its own Docker setup or grid to run scripts on. Each of those suites can be perfectly green while the end-to-end business process is broken.

He also cites industry figures to frame the stakes: most ERP projects run late, and a large share of those delays come from testing bottlenecks. Traditional, module-by-module testing, he says, simply has not kept up with how tightly the modules are now integrated.

## Orchestration is a contract, not a framework

The core idea is to leave each team's framework alone. The orchestration team works with the module owners and the business transformation team to collect the end-to-end scenarios, then chains the existing automation scripts to match them.

The glue is a centralized test database. Every module connects to it, and every run writes its results there automatically. When module one finishes, module two starts from module one's results rather than from hand-copied test data, so a scenario flows across modules the way a real transaction would.

His architecture has a few named parts:

- **An orchestration engine** acting as command central, triggering the GitLab pipelines for each module and recording each workflow's status.
- **An integration layer** holding pipeline information and test data.
- **Per-module execution frameworks**, deliberately left as each team built them.
- **Environment management** inside the orchestration layer, because copying production data down to SIT and dev environments is where validation rules and data quietly go missing when a separate team owns it.
- **Reporting and analytics** on top of the shared database.

That last point about environments is the most practical one in the talk. If the people orchestrating tests also own environment setup, the class of surprises where a test passes in one environment and fails in the next has one owner instead of three.

## Where AI fits, and where it is still a forecast

Sridhar lists four places to apply AI: test planning that ranks critical paths from user stories and past regression defects, test generation from your existing code repository and requirements, predictive analysis that flags likely failures when new code lands in GitLab, and self-healing scripts. He is upfront that the later stages are a roadmap: predictive quality first, then fully autonomous, self-configuring test systems toward the end of the decade, with QA engineers moving toward business-value work.

The talk quotes large percentage gains for environment setup time, execution time and delivery speed. Treat those as the targets the approach is aiming for in his context, and measure your own baseline before promising anyone the same numbers.

## Start with one module

His rollout advice is the least glamorous and most reusable part: start with a pilot on one critical ERP module, standardize naming and documentation so test assets can be reused, put API-first interfaces on the orchestration layer, build security checks into it, and invest in test data provisioning that can simulate real transactional flows. Then scale out over months, not weeks.

## Who should watch

QA leads and platform engineers on large ERP programmes, especially where several vendors or teams own different modules. If you test a single service with a single framework, the orchestration problem will feel abstract; if you have ever coordinated a cross-module regression by spreadsheet, it will feel very familiar.

## Related talks

- [Dana Scheider's Choose Your Own (QA) Adventure](https://www.conf42.com/Golang_2021_Dana_Scheider_testing_qa_quality_process) at Conf42 Golang 2021, on shaping a QA process.
- [Balraj Govindaraj on codeless automation and AI prompts for testers](https://www.conf42.com/Prompt_Engineering_2025_Balraj_Govindaraj_testing_automation_agile) at Conf42 Prompt Engineering 2025.
- [Pavan Kumar Bollineni on generative AI in cloud ERP](https://www.conf42.com/Machine_Learning_2025_Pavan_Kumar_Bollineni_cloud_erp) at Conf42 Machine Learning 2025.

[Watch Sridhar Dachepelly's talk](https://www.conf42.com/Golang_2025_Sridhar_Dachepelly_testing_erp_orchestration), part of [Conf42 Golang 2025](https://www.conf42.com/golang2025).

[Watch the talk on YouTube](https://youtu.be/wU1hVXTv1rI).

## Watch the talk

[Optimizing Test Orchestration in ERP Systems with Golang, AI, and Cloud-Native Architectures](https://www.conf42.com/Golang_2025_Sridhar_Dachepelly_testing_erp_orchestration) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
