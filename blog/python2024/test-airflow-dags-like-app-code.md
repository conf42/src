# Your Airflow DAGs are Python, so test them like Python

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/test-airflow-dags-like-app-code

In short: Tamara Janina Fingerlin (Astronomer) at Conf42 Python 2024 on testing Airflow DAGs locally and in CI with dag.test(), astro dev pytest and DAG rules

The worst way to learn a data pipeline broke is a Slack message from someone senior asking where their dashboard went. At Conf42 Python 2024, Tamara Janina Fingerlin, Developer Advocate at Astronomer, made the case that Airflow pipelines are just Python code, so every testing and CI/CD habit you apply to application code applies to them too, and then showed the full route from a laptop to production with every test on the way.

It is a practical, demo-heavy talk: the code lives in a public repository (astronomer/external-talk-demos, branch 2024-conf42-python-airflow-testing-prod), and everything she shows works with open source tools. You do not need to be an Astronomer customer.

## Why bother testing a DAG?

Her numbers set the stakes. Airflow has 12M+ monthly downloads, 2,800+ contributors and 1,600+ building blocks, and in an Astronomer survey of 806 users, 81% said Airflow is important or very important to their business. As Tamara Janina Fingerlin said at Conf42 Python 2024, "Airflow is the orchestrator to your data symphony", which means a wrong note lands on a dashboard a director is staring at.

Testing will not stop every failure, she says, but when something does go wrong, a tested pipeline tells you which parts you can trust while debugging.

## Local first: CLI commands and a debugger

Locally she uses the open source Astro CLI: `brew install astro`, `astro dev init` in an empty folder, `astro dev start`, and a minute or two later Airflow runs in Docker on localhost:8080 with two example DAGs. From there the testing toolkit is:

- `airflow dags test` runs one full DAG run; `airflow tasks test` runs a single task, handy for the one task in the middle of a long DAG you keep iterating on.
- `astro dev parse` catches import errors, duplicate task ids and accidental cycles (it is a directed acyclic graph, after all).
- `astro dev pytest` runs everything in the tests folder, with any Python framework, not just pytest.
- `astro dev upgrade-test` checks your DAGs against a newer Airflow or Astro Runtime version and diffs the pinned packages. In the demo it flagged a major pytest bump between runtime 10.2 and 10.3.

Her favourite lesser-known trick is `dag.test()`. Add an `if __name__ == "__main__"` block that calls `.test()` on the DAG object, and the DAG runs under the VS Code or PyCharm debugger like any script. You can pick an execution date (useful if you worry about date logic on 1 January), inject connections from a YAML file, swap variables and pass DAG conf. In the demo she flipped a variable from multiply to minus and got 14 - 23 instead of a product. Her verdict on the alternative: as a junior developer she had a lot of print statements in her code.

## Three kinds of tests, one command

In CI, a PR from a dev branch to staging runs `astro dev pytest`, which covers three test types:

- **DAG validation tests**, the Airflow-specific ones: is the DAG valid, plus custom rules that enforce architecture. Her examples: allow only approved schedules (so nobody ships a cron string that runs every five minutes instead of daily), require tags, allow only specific operators, and the classic one, assert `catchup=False` so a forgotten flag does not trigger a pile of backfills.
- **Unit tests** for your own code: custom hooks and operators, and functions inside `@task` tasks. Operators from provider packages are already tested upstream.
- **Integration tests** for real API calls, with a warning that they can cost money and time, "especially nowadays with llms."

The demo uses unittest, plain `assert` and pytest side by side to prove the point that the framework is your choice. Twelve tests pass; then she sets `catchup=True` and watches the validation test fail, which is exactly the job.

## From staging to production

The GitHub Actions workflow runs the same `astro dev pytest` command as her laptop, then deploys. She recommends letting code run a few days in a staging deployment as an end-to-end test, because some edge cases only show up with real data on certain days, then bundling PRs into a staging-to-production PR that runs the tests again. And one confession from experience: wait for the checks before you merge, even when you are 100% sure it is just a small change.

## Who should watch

Data engineers who already write DAGs but test them by clicking the trigger button and hoping. If you have never touched Airflow, the opening 101 on DAGs, tasks, decorators and operators gets you far enough to follow along.

## Related Conf42 talks

- Tamara Janina Fingerlin on [orchestrating workflows with Apache Airflow](https://www.conf42.com/Machine_Learning_2023_Tamara_Janina_Fingerlin_orchestrating_workflows_apache_airflow) at Conf42 Machine Learning 2023.
- Aliaksandr Sheliutsin on [getting more out of Airflow pipelines](https://www.conf42.com/DevOps_2024_Aliaksandr_Sheliutsin_leverage_airflow_pipelines) at Conf42 DevOps 2024.
- Sruthi Erra Hareram on [ETL optimisation with Airflow](https://www.conf42.com/Kube_Native_2025_Sruthi_Erra_Hareram_etl_airflow_optimization) at Conf42 Kube Native 2025.

[Watch Tamara Janina Fingerlin's talk](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines)

[Watch the talk on YouTube](https://youtu.be/NHq8gUS5Kb4).

## Watch the talk

[How to use common Python frameworks to test Apache Airflow data pipelines](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
