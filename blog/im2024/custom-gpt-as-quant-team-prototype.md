# A custom GPT briefed like a whole quant team

Conf42 Blog, 2026-12-11. https://www.conf42.com/blog/im2024/custom-gpt-as-quant-team-prototype

In short: Arsalan Sheikh (ex-Oracle) at Conf42 Incident Management 2024 on prototyping an algorithmic trading system with a custom GPT-4o and GitHub Copilot

Most people prompt an LLM like a vending machine. Arsalan Sheikh, who works in treasury and capital markets (ex-Oracle), briefs his like a project kickoff. At Conf42 Incident Management 2024 he showed how he built QuantLab, a custom GPT on GPT-4o, fed it a delivery methodology, a team structure, a system architecture and a research paper, and used it with GitHub Copilot in Visual Studio Code to prototype an algorithmic trading system in Python without waiting for a team to free up.

It is a practitioner's workflow talk with a live walkthrough, and explicitly not financial advice: he calls the trading strategy educational.

## Why does a domain expert need to prototype at all?

His pitch is personal. He comes from business, program management and technology, and generative AI means someone who understands the business problem can iterate on a solution directly. He is careful not to oversell the tool: "an AI tool is just a tool," Arsalan Sheikh said at Conf42 Incident Management 2024, and the secret sauce is still the person with the skills. His list is long: math and statistics, software engineering, data science, cloud and big data, problem solving, ethics, domain knowledge, and the collaboration skills to build anything at scale.

He frames the domain as time series analysis, which reaches well beyond finance: patient monitoring, predictive maintenance, demand forecasting, energy load forecasting, weather, network traffic and fraud detection. The trading system is his worked example, but the method is meant to carry over to any timestamped data.

## Give the model a process before you give it a task

The most transferable idea is how much structure he loads into the GPT before asking for a single line of code. He mapped CRISP-DM, the data science methodology, onto lean development and trained QuantLab to follow that flow, so the model works through business understanding, data preparation, modelling, evaluation and deployment in order instead of wandering off. The stated reason is hallucination: give a precise context of how things should get done, and the output stays on track.

Then he gives it an org chart. QuantLab is told it represents software developers, data scientists, data analysts, domain experts, QA, security specialists, DevOps and data engineers, who should question each other and validate the prototype. "Why reinvent the wheel when we know a structure works like this?" was his justification. A one-person project with a simulated stand-up, essentially.

## The architecture and the inputs

The model also gets the target architecture: data ingestion from a broker source, preprocessing, strategy implementation, a backtesting agent, risk management, trade execution, parameter optimisation, and monitoring and logging so he can debug the result. He lists the modules, their functions and candidate design patterns, and leaves room for the design to evolve through the conversation.

The context inputs are three: historical time series data so the model works with real data points, a published research paper describing a trading strategy he found promising, and starter code from earlier projects he knew to be bug-free, so the generated code matches the way he likes to write and read Python. Building QuantLab took about a week of prompting back and forth before he was happy with the output.

## From QuantLab to Copilot and back

The toolchain loop goes like this. QuantLab handles research, requirements, solution architecture and boilerplate, much of it in a Jupyter notebook. The code moves into Visual Studio Code, where GitHub Copilot refactors it, suggests a project structure and helps debug and test. Processed market data goes back into QuantLab for exploratory analysis and charts, the insights drive a parameter-tuning run in VS Code, and the cycle repeats until the output is good enough to call a prototype. One nice engineering touch: strategy and user parameters live in a separate JSON configuration, so a future front end could change the strategy without touching code.

The demo shows the real chat history with QuantLab, including the custom GPT's instructions and knowledge files (tables and diagrams), and the notebook in VS Code. QuantLab is public, so viewers with a ChatGPT subscription can try it.

## Who should watch

Analysts and domain experts who code a bit and want a disciplined way to use ChatGPT and Copilot for prototypes, and engineers curious how much up-front context changes the quality of generated code. Quants looking for a strategy or performance numbers will not find them here; the talk is about the method.

## Related Conf42 talks

- Sunny Guntuka on [algorithmic trading with Python](https://www.conf42.com/Python_2025_Sunny_Guntuka_trading_algorithmic_python) at Conf42 Python 2025.
- Piotr Stepinski on [time series forecasting](https://www.conf42.com/Machine_Learning_2024_Piotr_Stepinski_forecasting_timeseries) at Conf42 Machine Learning 2024.
- Peter De Tender on [Microsoft Copilot capabilities](https://www.conf42.com/Prompt_Engineering_2024_Peter_De_Tender_copilot_capabilities_microsoft) at Conf42 Prompt Engineering 2024.

[Watch Arsalan Sheikh's talk](https://www.conf42.com/Incident_Management_2024_Arsalan_Sheikh_7_ai_python_financial)

[Watch the talk on YouTube](https://youtu.be/9IwiCaoqGEI).

## Watch the talk

[Using AI & Python to Prototype Financial Analysis Solutions](https://www.conf42.com/Incident_Management_2024_Arsalan_Sheikh_7_ai_python_financial) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
