# The Bot Did it: Making AI agent changes Traceable, Reversible and Reviewable

A talk at [Conf42 DevOps 2027](https://www.conf42.com/devops2027) by [Shaalmali](https://www.conf42.com/speaker_Shaalmali) (Sr Site Reliability Engineer @ stealth), January 21 2027. Page: https://www.conf42.com/DevOps_2027_Shaalmali_agent_traceable_reversible

## Abstract

A year ago, nobody on my team had to ask “which bot pushed this?” Now agents open pull requests, flip flags and kick off deploys and most of them do it with someone’s personal token. That works fine until something breaks. Then the change record says a developer made the change, the developer says they didn’t, and the first twenty minutes of the incident go to figuring out who or what acted.

This talk is about that gap. I don’t think the answer is a smarter model or a longer prompt. It’s the existing operational stuff SREs already own: knowing who made a change, being able to undo it, and writing down what happened afterward. I will argue for three things:

1. Give agents their own identity so changes are traceable.
2. Decide how much oversight an action needs by how easily it can be reversed, instead of asking a human to approve everything (people learn to click through that fast).
3. Add a few fields to change and incident records so agent changes show up in a review.

It’s for on-call engineers, SREs and platform people who expect agents to touch production soon, or already see it happening. You don’t need any AI background. I’m sharing material that hasn’t been published elsewhere, and I’ll be upfront about where it didn’t work for us.

## How to cite this talk

Shaalmali, "The Bot Did it: Making AI agent changes Traceable, Reversible and Reviewable", Conf42 DevOps 2027, January 21 2027. https://www.conf42.com/DevOps_2027_Shaalmali_agent_traceable_reversible
