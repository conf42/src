# Word of The Hour - one vocabulary word, 30 social feeds, every hour

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/word-of-the-hour-python-api

In short: Michael Wehar (Swarthmore College) at Conf42 Python 2023 on the Python behind Word of The Hour, and an API that adds its words to your own apps

Every hour, Word of The Hour posts one vocabulary word with English definitions and translations into over a dozen languages, across web, Android, iOS, Slack, Roku, Fire TV, Electron and more. At Conf42 Python 2023, its creator Michael Wehar, a professor at Swarthmore College, showed where Python does the work behind the project, and introduced a small Word of The Hour API that lets any Python app pull in the current word with one call.

It's a short, friendly talk: part tour of a hobby-scale multi-platform product, part invitation for Python developers to build language tools with it.

## Why one word an hour?

The goal, as Wehar puts it, is that language learning is tough, so the tool serves small, digestible content on a regular interval to keep learners going. Roku turns out to be one of its most popular platforms, where it runs as an active screensaver; the word of the hour sneaking onto the living-room TV is the kind of spaced repetition nobody has to schedule.

## Picking 200,000 words down to one

Python handles three jobs, and the first is choosing the words. The pipeline starts with data on over 200,000 words, generates features for each (based on frequency, dependency between words, and the contexts a word appears in), then ranks and filters them. The toolkit is plain standard Python: file IO to read the text and language data, dictionaries mapping each word to what's known about it, sorting to rank, and regex to detect patterns in the data. "In Python, all of these things are readily available," Michael Wehar said at Conf42 Python 2023.

## Crowdsourcing 40 languages through Google Sheets

The second job is translations. Users submit them into Google Sheets for 40 languages, and Python scrapes the sheets and merges the results with past submissions. The project has received over 35,000 crowdsourced translations, many of them edited and re-edited since, so the real count of contributions is higher. Two groups of volunteers stand out: Portuguese and Cornish. Yes, Cornish.

The flow is: read past data, request the sheets, filter submissions against basic quality standards, then commit the result to git, so every change is recorded and there's a checkpoint to see how the data looked at any point in time. It's a low-tech, sturdy setup: a spreadsheet as the contribution UI and git as the audit log.

## Posting to 30 pages every hour

The third job is distribution: posts to about 30 social media pages every hour, using each platform's API plus the Word of The Hour API or direct endpoints to fetch the current word. Wehar is candid that not all of this is Python today. One platform used to get images posted from Python every hour or few hours, and the Discord bot that posts hourly is Python, but other feeds run on other stacks. Adding a new page in Python means input arguments to choose where and how to post, some text formatting to satisfy each platform's rules on characters and patterns, and that platform's API.

## The API: call fetch and you're done

The part he was most excited to present is the Word of The Hour Python API on GitHub (MichaelWehar/Word-of-The-Hour-API). Clone the repo, import `WothAPI`, call `fetch()`, and you get a dictionary with the keys `word`, `definitions` and `translations`. His demo runs a `test.py` with four checks: the current word, whether there's a German translation, all translations, and the definitions. The word on the day was grant, and it had no German translation yet; crowdsourcing welcome.

## Who should watch

Python developers looking for a small, real dataset to build a language tool, bot or widget around, and anyone running a side project across many platforms who wants to see how little machinery it can take. It's short, and it isn't an NLP talk, so don't expect models or embeddings.

## Related Conf42 talks

- Anton Kalik on [translating words across multiple languages](https://www.conf42.com/JavaScript_2022_Anton_Kalik_words_translation_multilanguages) at Conf42 JavaScript 2022.
- Jose Haro Peralta on [successful API integrations](https://www.conf42.com/Python_2021_Jose_Haro_Peralta_successful_API_integrations) at Conf42 Python 2021.
- Ignas Galvelis on [blockchain for crowdsourcing data](https://www.conf42.com/Chaos_Engineering_2022_Ignas_Galvelis_application_for_blockchain_in_crowdsourcing_data) at Conf42 Chaos Engineering 2022.

[Watch Michael Wehar's talk](https://www.conf42.com/Python_2023_Michael_Wehar_build_applications_language_learning)

[Watch the talk on YouTube](https://youtu.be/shmYqKS7RcE).

## Watch the talk

[Using Python to Build Applications for Language Learning](https://www.conf42.com/Python_2023_Michael_Wehar_build_applications_language_learning) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
