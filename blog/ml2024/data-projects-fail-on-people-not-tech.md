# Your data project failed before you picked Snowflake

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/data-projects-fail-on-people-not-tech

In short: Jesse Anderson (Big Data Institute) at Conf42 Machine Learning 2024 on why 85% of data projects fail, and the who, what, when, where and how that prevent it

Social media will tell you a data project failed because someone picked Snowflake over Databricks, or Python over Rust. Jesse Anderson, Managing Director of Big Data Institute and author of the book Data Teams, disagrees. At Conf42 Machine Learning 2024 he starts from Gartner's figure that 85% of data projects fail, which matches his own experience, and argues that technology is only one small, if important, piece. The rest is who, what, when, where and how.

## Who: three teams, in the right ratio

Hiring a bunch of data scientists and hoping for the best doesn't work. You need data scientists, data engineers and operations engineers, and you need more data engineers than data scientists. Asked which team matters most, his answer is all three. Without data engineering you lack software engineering and distributed systems skills; without operations nobody keeps things running; without data science, why bother at all?

## What: AI is not a strategy

"AI is not a business value," Jesse Anderson said at Conf42 Machine Learning 2024. Applying data and AI to something specific can create value, but there must be a clear, attainable path to it. A board-level data strategy that says "we're going to use our customer data to understand our customers better" has no plan, no execution and nothing to measure.

## When: neither yesterday nor whenever

Two failure modes. Unattainable deadlines, often from executives who read a vendor's claim that data is easy, set the team up to fail on day one. "When it's ready" teams never ship. And with the economy as it is, projects that take too long to generate value get cancelled, whatever the board said about having all the time in the world.

## Where: don't trust the vendor diagram

Novice teams copy a vendor's or cloud provider's reference architecture, and that architecture says to use the vendor's technology for everything, because marketing wrote it. Get an architecture review from someone who has done it before.

The same goes for conference architectures. Uber's big data platform went through three generations, each a response to a limit they hit. Copying the third generation means building for someone else's problems. Don't over-engineer, don't copy, and move only when necessary.

## How: one to three things, not ten

Teams that try ten things at once finish none of them, and the context switching makes the total take two or three times longer. His advice when mentoring: a singular focus of one to three things, ideally one or two.

## Bonus: why is the data valuable?

Eventually an accountant will ask why you cost so much. "I look for a ten x Roi in this investment," he said: spend €100,000, aim for €1 million. The number comes from the business customer, so ask them. The target gets business people's attention, and it leaves a cushion: hit only 5x and you are still at €500,000.

## The gaps aren't all technical

AI projects are rarely just new technology; they are organisational, people and skill changes. A data warehouse team renamed to data engineers without programming skills is a gap no tool fixes. These problems don't fix themselves, so get help: outsourcing, technical or management consulting.

He also likes to invert: imagine the project failed and ask why. Ask how good a data engineer is at data science, and vice versa. Ask what the business would say if the cluster were turned off; "What cluster?" is a bad sign.

## What the survey showed

His 2023 Data Teams survey got 81 responses from companies of all sizes. The highest and lowest value creators faced similar challenges. The difference: high-value teams used more methodologies, had two to three teams rather than one or two, and followed far more best practices.

## Who should watch

Data team leads, engineering managers and anyone writing a data strategy slide. If you are mid-project and can't answer one of his questions, he says, answer it now.

## Related Conf42 talks

- Vincenzo Santonastaso on [pipelines for data teams](https://www.conf42.com/Platform_Engineering_2026_Vincenzo_Santonastaso_pipelines_data_teams) at Conf42 Platform Engineering 2026.
- Hui Xiang Chua on [data engineering projects](https://www.conf42.com/Python_2021_Hui_Xiang_Chua_data_engineering_projects) at Conf42 Python 2021.
- Quoc Cuong Nguyen on [data-driven product discovery](https://www.conf42.com/Machine_Learning_2024_Quoc_Cuong_Nguyen_datadriven_product_discovery) at the same event.

[Watch Jesse Anderson's talk](https://www.conf42.com/Machine_Learning_2024_Jesse_Anderson_data_projects_failure)

[Watch the talk on YouTube](https://youtu.be/m-VNtU9uzvk).

## Watch the talk

[Why Most Data Projects Fail and How to Avoid It](https://www.conf42.com/Machine_Learning_2024_Jesse_Anderson_data_projects_failure) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
