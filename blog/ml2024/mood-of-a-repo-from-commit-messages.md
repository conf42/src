# Reading a team's mood from 35,000 commit messages

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/mood-of-a-repo-from-commit-messages

In short: Pavel Perfilov at Conf42 Machine Learning 2024 on mining Git commit messages with NLTK, TextBlob and Hugging Face models for team insight

Developers rarely read the git log unless they need to travel back in time, and managers never do. Pavel Perfilov, who has spent 15+ years in fintech as developer, engineer, project manager and product manager, argued at [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Pavel_Perfilov_code_insight_pattern) that commit messages are an overlooked data source on how a project and its people are doing, and he runs a full NLP pipeline over the pandas repository in a Jupyter notebook to prove it.

The use cases are theoretical and the data is open source, as he says up front; the code is a notebook you can rerun on your own repos. The abstract mentions Apache Tika, which doesn't feature in the talk.

## Why would a manager care about commit messages?

His scenario: a new project manager inherits five long-running projects. Requirements, plans and documentation tell you what should be happening; learning how people actually feel and work can take months or a year. Classic management theory (planning, organising, leading, controlling) is missing context, emotions and sentiment. Commit messages are noisy and low level, which is exactly why nobody mines them, and exactly what NLP is for.

## What does cleaning a git log involve?

More regex than you'd hope. He pulls messages, timestamps and author emails from pandas into a DataFrame, then strips Git and CI keywords, emails, links and merge messages, and pulls out abbreviations. Descriptive stats come first: contributions and unique contributors per year trace a classic product life cycle curve, summer is quieter, and a handful of top contributors carry the project.

Word counts are useless until stop words go, then tokenising and lemmatising with NLTK's WordNet lemmatizer leaves a vocabulary that reads like a developer's. A few lemmas are enough to classify messages as features or bugs and chart both over time.

## Can you trust sentiment scores on dev slang?

Partly, and he is blunt about the catch. The fastest negative-sentiment detector turns out to be a swear-word search (some developers use them more than others; he hopes your company has a policy). WordNet-based scores flag words like error and problem as negative and improving and refinement as positive, so you can track scores per person and per period. TextBlob adds polarity and subjectivity with almost no code; polarity over the years swings like a sinusoid, and feature commits skew more positive than bug fixes.

"The most of the words of the dev slang are having the negative sentiments, so don't be surprised if you get the horrible scores," Pavel Perfilov said at Conf42 Machine Learning 2024. His advice: always check the original commits behind a score.

## What do transformer models add?

Emotions instead of a single polarity number. A pre-trained emotion classifier from Hugging Face, run on a sample of 2,000 commits (about five minutes on his laptop), tags messages with labels such as annoyance, disapproval, confusion and anger. Neutral and approval dominate; drop them and annoyance and disapproval track the project's busiest periods, topping the chart in 2020, one of the busiest years for contributions. Positive emotions are scarce. Some labels are clearly triggered by single words or capital letters, so he says the model would need fine-tuning on commit text.

## Can it summarise what someone has been doing?

Yes, with a trick. Summarise each of a contributor's last ten messages with a news-trained Facebook summarisation model, then summarise the combined summaries, because one pass over mixed-context text gets messy. The ChatGPT API does better, and lets him change the prompt to get a shorter, emotional, or what-was-good-and-what-was-bad version. His closing advice: "NLP programming is very iterative so be ready."

## Who should watch

Team leads and engineering managers curious about what their repos say beyond DORA metrics, and data folks who want a ready notebook for practising NLP on text they already have. Anyone uneasy about per-developer sentiment dashboards should watch too: the talk shows how easily the scores mislead, which is an argument for treating them as prompts for a conversation, not a performance review.

## Related Conf42 talks

- Vishal Khadake on [NLP and sentiment analysis](https://www.conf42.com/Incident_Management_2024_Vishal_Khadake_49_nlp_sentiment_language) at Conf42 Incident Management 2024.
- Christian Denich and Robert Hoffmann on [developer productivity platforms](https://www.conf42.com/Cloud_Native_2024_Christian_Denich_Robert_Hoffmann_developer_productivity_platforms) at Conf42 Cloud Native 2024.
- Rob Richardson on [Git tools for development](https://www.conf42.com/Python_2021_Rob_Richardson_Git_tools_development) at Conf42 Python 2021.

[Watch the talk on YouTube](https://youtu.be/c7pWif_qx9E).

## Watch the talk

[From Code to Insight: Using NLP and Pattern Analysis in Git History](https://www.conf42.com/Machine_Learning_2024_Pavel_Perfilov_code_insight_pattern) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
