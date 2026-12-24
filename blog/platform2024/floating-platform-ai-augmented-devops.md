# Map the value stream first, then let AI float on a platform

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/floating-platform-ai-augmented-devops

In short: Romano Roth (Zuhlke Group) at Conf42 Platform Engineering 2024 on value stream mapping, floating platforms and AI as a platform capability

When the CIO says "we need to have AI", Romano Roth asks why, and then gets out the sticky notes. At Conf42 Platform Engineering 2024, Roth, Global Chief of DevOps and partner at Zühlke, argues that AI-augmented DevOps only works on two foundations: a value stream map that shows where the real bottleneck is, and a platform built so that AI becomes one more self-service capability. He then demos what that looks like on the platform Zühlke built with LGT, a bank in Liechtenstein.

Roth has been at Zühlke for 22 years, organises the DevOps Meetup Zürich and DevOpsDays Zürich, and has more than 250 videos on his YouTube channel, so this is a practitioner's talk with a working system behind it.

## Where should AI go in your delivery process?

Wherever value stream mapping says it hurts. Get everyone who touches a product from idea to production into a room, list the steps, name who owns each, then measure process time (actual work), lead time (including waiting), and percent complete and accurate (how often work bounces back). In his example, testing has 8 hours of process time against 336 hours of lead time, and only 50% of its output is right first time. Across the whole stream: 161 hours of work inside 2,160 hours of lead time, an activity ratio of 7%.

That map tells you where to aim. Roth's caveat is the important bit: a process change may fix the bottleneck better than any model, so think of AI last. Where AI does fit, he lists options per stage, adapted from Gartner: risk and delivery prediction in planning, Copilot-style help in code, auto-remediation of vulnerabilities in build, change impact analysis and intelligent test selection in test, deployment health checks with automatic rollback, configuration drift fixes in operate, and AIOps pattern recognition and root-cause analysis in monitor.

## Why does a platform matter for AI?

Because AI only scales on standardisation. Many teams with their own local tooling become small product teams on a self-service platform run by a platform team that treats the platform as a product. Product teams create value for customers; the platform team creates value for product teams.

His architecture has the internal developer portal, often Backstage, as a thin top layer, which he says is why some companies are disappointed with Backstage: the provisioning, automation and integration layers below it are the real work. Tools are integrated through adapters, so replacing one is cheap. "I even don't know how long GitLab will be on the market," Romano Roth said at Conf42 Platform Engineering 2024, hence a GitLab adapter under a unified repository block.

## What is a floating platform?

His key principle. Plug in tools and vendor platforms (GitHub, GitLab, cloud providers) and build developer experience on top, but "What you never, ever should do is duplicate a feature from one of the tools or from one of the platforms below." Integrate, and the platform floats up as the tools ship new features. Hide, abstract or duplicate, and "your platform will start to sink."

Inside that platform AI is one capability, though a large one: apps such as chatbots and coding assistants, tooling such as prompt engineering, RAG and vector databases, a model hub, and the GenAI infrastructure APIs at the bottom.

## What does the demo show?

A governed internal chat at Zühlke where employees do not need to know which LLM is behind it, so the provider can be swapped. A container registry with an analyse button that sends image layers to a model tuned for container image analysis, built because the platform team was too small to help every team with its images. Namespace log analysis on Kubernetes. A service catalog offering Azure OpenAI and an LLM platform, on which developers built a project reference finder for bids and a set of agents with tuned system prompts, including a company analyser. Next up: a fix-it button that turns a log finding into a pull request, and a coding assistant on the platform's AI services to avoid per-seat subscriptions.

## Who should watch

Platform leads under pressure to add AI to the SDLC who want a method instead of a shopping list. The value stream section alone is worth the time.

## Related Conf42 talks

- Ajay Chankramath on [AI-augmented platform engineering](https://www.conf42.com/Platform_Engineering_2024_Ajay_Chankramath_aiaugmented_platform_engineering) at the same event.
- Steve Pereira on [flow engineering and value streams](https://www.conf42.com/DevSecOps_2022_Steve_Pereira_flow_engineering_boost_velocity_quality_happiness_value_stream) at Conf42 DevSecOps 2022.
- Alejandro Mercado on [AI for DevOps efficiency](https://www.conf42.com/DevOps_2025_Alejandro_Mercado_ai_devops_efficiency) at Conf42 DevOps 2025.

[Watch Romano Roth's talk](https://www.conf42.com/Platform_Engineering_2024_Romano_Roth_aiaugmented_devops_engineering)

[Watch the talk on YouTube](https://youtu.be/CNhoyLoZRJY).

## Watch the talk

[AI-Augmented DevOps with Platform Engineering](https://www.conf42.com/Platform_Engineering_2024_Romano_Roth_aiaugmented_devops_engineering) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
