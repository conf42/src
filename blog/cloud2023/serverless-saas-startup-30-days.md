# A paying SaaS in 30 days, and the code was the easy part

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/cloud2023/serverless-saas-startup-30-days

In short: Sam Williams (Complete Coding) at Conf42 Cloud Native 2023 on launching a serverless SaaS on AWS in 30 days and finding paying users fast

Sam Williams gave himself 30 days to build a startup and get someone to pay for it. At Conf42 Cloud Native 2023, the founder of Complete Coding tells how that went: a serverless app on AWS, built in days rather than months, that ended the month with 300 free users, six paying users and $140 in revenue. His conclusion is that serverless made the building the least of his problems; finding a painful problem and getting it in front of people was the real work.

This is a founder's story, not an architecture walkthrough: the talk is about scope, validation and marketing.

## Why a 30-day limit?

Williams has a list of failed startups that all went the same way: months of evenings and weekends, a launch, then a few free users and nobody paying. So he borrowed Pieter Levels' 30-day rule (Levels shipped twelve startups in twelve months) and adapted it to four challenges a year around consulting and his YouTube channel. A paying user within 30 days means the idea is worth pursuing; none means move on.

He named three challenges up front: keep the architecture simple enough that building doesn't eat the month, find a problem painful enough that people pay to fix it, and get the product in front of people, which is hard for someone who calls himself a developer through and through.

## Where did the idea come from?

LinkedIn. Creator advice says to comment on posts from five or ten creators in your niche, because their audience then sees you. Another post showed a creator spending one and a half to two hours a day writing comments, which nobody with a job can justify. Williams pasted a post into ChatGPT with a prompt to act as a software engineer and write an engaging comment, and the result, though wordy, had more depth than the canned replies other tools produced. The product became LinkedIn Power Tools.

## Validation, half done

Technical validation was easy for him: five years of serverless proof-of-concept work, prior Chrome extensions with user login, and a working ChatGPT test. Customer validation was partial. Both LinkedIn posts came from people already paid to grow accounts, and the comments under them were full of people wanting to comment more but lacking the time. What he admits he should have done is message those commenters, ask how much time they have and what they would pay, and consider selling to copywriters and ghostwriters as a B2B tool. Landing pages, presales and surveys help, but talking to the target customer matters most.

## The build: three days to an extension

The MVP was a Chrome extension that adds a button under LinkedIn posts, sends the post text to an API, and types the generated comment back into the comment box. He deliberately avoided full automation, partly to keep users from getting blocked and partly so they add their own voice. Sam Williams said at Conf42 Cloud Native 2023: "So I did something a little bit cheeky. I added a fake typing speed." The comment appears word by word, people read it as it types, and they edit what doesn't sound like them.

The extension and APIs took about three days. He then recorded a demo and posted it to LinkedIn: over 17,000 views and 52 comments, some enthusiastic, some telling him to burn it with fire. A website-builder landing page turned that into a waitlist of 25 for the beta and 69 by launch. For the real site he bought a React template rather than spend the month on CSS, and for billing used Stripe with a custom webhook-driven subscription integration, which took a couple of days of business logic on top of the serverless plumbing.

## Launch, first payment, and the marketing wall

He launched on day 17. Three days later he had over 100 free users and no paying ones, until a notification one night announced the first payment. The most valuable feature after launch came from beta feedback: per-comment tone of voice, including adding a question or a quote, which drew far more replies from original posters. A month after the challenge, the product was still doing over $120 in monthly recurring revenue.

He credits two unfair advantages: years of shipping serverless MVPs, and 14,000 LinkedIn followers who happened to be exactly the target audience. That second one is also the limit, since posting to your own network doesn't scale, and SEO, ads or affiliates need more than 30 days. His next plan is a month spent only on marketing, more customer conversations, and a B2B model, because at $30 a month a consumer product needs huge numbers of users.

## Who should watch

Developers with a side-project graveyard, and anyone who thinks the infrastructure is what's stopping them from launching. Serverless gets credit for speed and pay-per-use cost when nobody shows up, but the useful parts are the validation mistakes and the scope cuts.

## Related Conf42 talks

- Daniel Bass on [building a serverless fintech startup on Azure](https://www.conf42.com/Cloud_Native_2021_Daniel_Bass_serverless_fintech_startup_azure) at Conf42 Cloud Native 2021.
- Daniel Paulus on [going from quarterly to weekly releases in a small startup](https://www.conf42.com/DevOps_2024_Daniel_Paulus_releases_weekly_small_startup) at Conf42 DevOps 2024.
- Luciano Mammino on [writing your Lambdas in Rust](https://www.conf42.com/Cloud_Native_2023_Luciano_Mammino_lambdas_rust), also at Conf42 Cloud Native 2023.

[Watch Sam Williams's talk](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days)

[Watch the talk on YouTube](https://youtu.be/sRUcT0avoww).

## Watch the talk

[How I built a serverless first SaaS startup in 30 days](https://www.conf42.com/Cloud_Native_2023_Sam_Williams_serverless_first_saas_startup_in_30_days) at Conf42 Cloud Native 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
