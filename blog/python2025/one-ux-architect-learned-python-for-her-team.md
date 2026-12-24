# One UX architect learned Python, and her whole team got faster

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/one-ux-architect-learned-python-for-her-team

In short: Liv McFarlin of Wheels at Conf42 Python 2025 on fake prototype data, a Streamlit style guide and local LLMs for qualitative research.

One person on a UX team learning Python can change what the whole team is able to do. That is the argument Liv McFarlin, Principal UX Architect at Wheels, makes at Conf42 Python 2025, walking through what she built since 2021 for design, research and collaboration at a fleet management company.

She says up front that this is not a technical talk: little code, no implementation walkthroughs. What you get instead is a working map of where Python pays off for people who are not software engineers, and an honest list of where the constraints (time, IT support, colleagues who don't want to learn Python) bent the plans.

## Fake data is the cheapest prototyping speedup

The first win was boring in the best way. Prototypes at Wheels need anywhere between 50 and 300 data points to feel real: names, phone numbers, postal codes, but also VINs, licence plates and company IDs. Before Python, designers either copied ten hand-made rows over and over or hopped between VIN and plate generator websites, then cleaned the results. McFarlin puts it at 30 minutes to an hour per prototype, before debugging why a filter now catches too many rows.

Her answer is a small package called Data Generator: Python scripts plus text files that emit fake core data points as Excel or PDF, with care taken not to accidentally produce a real VIN. Excel won, because it drops into both Axure and Figma. The first version had a UI built with MLJAR Studio; access problems killed the UI, and it now runs from the command line or a Jupyter notebook. Anyone who has watched an internal tool die in the access-request queue will recognise that move.

## A style guide that lives where the other team lives

The second story is about a partner team building data products in Streamlit, outside the UX team's corner of the org and without access to its design system assets. Pointing them at a style guide and walking away felt wrong, so McFarlin rebuilt a substantial part of the guide as a Streamlit app: colour pages for light and dark mode with CSS variable names and hex codes, an icon library with snippets and file paths, a style sheet with the web fonts.

The trick she highlights is that Streamlit lets you write Python functions that generate chunks of HTML and treat them like components. Not everything ports. Buttons, radio buttons, tabs, inputs, notifications and modals had to be rebuilt from scratch using a React template, and at the time of the talk only buttons and input fields were done. That kind of detail is why the talk is worth watching: it reports the half-finished state, not a press release.

## Research is where Python shines

The longest section covers qualitative analysis, which is most of the team's data: user tests, interviews, surveys. Tagging comments by hand can take a week or more. Her progression ran from sentiment analysis (VADER on a survey of roughly 3,000 responses) and basic text metrics, through topic modelling, to Hugging Face models and spaCy, where custom NER tags let the team spot which products and features a comment mentions.

Then came LLMs: scikit-llm with OpenAI for zero-shot and few-shot classification, results reviewed by two people, and team guidelines that pair every LLM analysis with a UXer who knows the domain. Safety concerns pushed the work to Ollama and Meta's Llama running locally, and McFarlin reports no drop in classification quality after the switch. On the quantitative side, Python moved the team past Excel into cluster analysis, association mining and network analysis.

## Know when to park the idea

Not everything shipped. A LangChain SQL chain over a PostgreSQL database was parked because nobody could guarantee the right queries came back, and the database design work was beyond a small team. A ChromaDB plus LangChain plus Ollama tool that generates summaries, topics and metadata for a library of 100+ external PDFs is in progress, with LlamaIndex and a RAG design as the next step. Her closing advice is practical: automate the repetitive and draining work, don't assume colleagues can or want to do what you do, step back when an idea costs more than you have, and don't wait for support before building a small version.

## Who should watch

Designers and researchers who suspect a little Python would help, and engineers who support a UX team and wonder what it actually needs. If you want code-heavy Streamlit or RAG internals, this is the wrong talk; it is a field report from someone doing it alone.

## Related Conf42 talks

- [Peter Vidos on interactive, animated reports in Streamlit with ipyvizzu](https://www.conf42.com/Python_2023_Peter_Vidos_reports_streamlit_ipyvizzu) (Conf42 Python 2023)
- [Akshay Jain on topic modelling for text documents with NLP](https://www.conf42.com/Machine_Learning_2024_Akshay_Jain_topic_modelling_text) (Conf42 Machine Learning 2024)
- [Vishal Khadake on sentiment analysis for incident management](https://www.conf42.com/Incident_Management_2024_Vishal_Khadake_49_nlp_sentiment_language) (Conf42 Incident Management 2024)

[Watch Liv McFarlin's talk](https://www.conf42.com/Python_2025_Liv_McFarlin_python_ux_innovation)

[Watch the talk on YouTube](https://youtu.be/3HN5_EPdnV0).

## Watch the talk

[Python + UX Teams: Supporting Research and Innovation Smartly](https://www.conf42.com/Python_2025_Liv_McFarlin_python_ux_innovation) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
