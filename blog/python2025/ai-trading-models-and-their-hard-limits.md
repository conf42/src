# Reinforcement learning, LSTMs and sentiment in AI trading, plus the catch

Conf42 Blog, 2026-12-06. https://www.conf42.com/blog/python2025/ai-trading-models-and-their-hard-limits

In short: Sunny Guntuka at Conf42 Python 2025 on reinforcement learning, LSTMs and sentiment analysis in algorithmic trading, and the bias and black-box problems.

Markets run on numbers and on nerves, and an AI trading system has to read both. At Conf42 Python 2025, [Sunny Guntuka](https://www.conf42.com/Python_2025_Sunny_Guntuka_trading_algorithmic_python), a senior data analyst, gave a quick tour of the three AI techniques doing the work in algorithmic trading (reinforcement learning, LSTM networks and sentiment analysis) and of the problems that keep them from being a money printer.

It is a short talk, under seven minutes, pitched as a briefing for developers curious about finance. There is no code, so the Python in the title is implied rather than shown.

## Reinforcement learning adapts when the regime shifts

Guntuka's first technique is reinforcement learning: a model that learns by trying strategies, observing the outcome and improving. His argument for it is the weakness of traditional models, which struggle when market conditions shift. An RL agent keeps adjusting its strategy, and he pictures a trading bot that learns from past trades, adapts to market shifts and manages risk without human intervention. He claims AI-driven strategies improve risk-adjusted returns by up to 25 percent; the talk does not say where that figure comes from, so read it as the optimistic end.

## LSTMs remember what simpler models forget

Next come long short-term memory networks for price prediction. Their selling point, in his telling, is that they capture long-term dependencies in historical prices that simpler models miss and surface hidden trends, with a predictive accuracy gain of 15 percent over standard techniques. The relevance for high-frequency trading is anticipating movements slightly earlier than everyone else.

## Sentiment is a data feed too

The third leg is sentiment analysis, scanning news, earnings reports and social media in real time. His line is that markets run on emotion as well as numbers, because investor psychology drives prices. He says traders using sentiment have seen a 10 percent increase in intraday performance, most of all in small-cap stocks, where one headline can move the price.

## The catch, in four parts

The section worth more of your time is the list of problems:

- **Data overload.** Too much data can overwhelm models; he goes as far as linking it to hallucination.
- **Bias.** Models trained on biased historical data make biased decisions.
- **Regulatory compliance.** Financial AI has to meet strict legal and transparency standards.
- **Black boxes.** Many models can't explain why a decision was made, which is awkward when a regulator or a risk committee asks.

His conclusion is that AI in trading has to be implemented ethically and responsibly, with infrastructure to match: high-performance computing, millisecond execution, and compliance built into the system rather than bolted on.

## What comes next, and what developers need

He looks ahead to quantum computing for portfolio optimisation and risk (with a very large speed-up figure that is best taken as a forecast, not a spec) and federated learning, where institutions train models without the data leaving the building, for privacy and shared intelligence.

For developers, his advice is that financial acumen (market dynamics, risk management, regulation) matters as much as reinforcement learning and model optimisation, and that transparency and fairness are part of the job, not an afterthought.

## Who should watch

Python and data engineers wondering what ML work in trading looks like at the concept level, in under seven minutes. Quants and anyone who has shipped a trading model will find it introductory.

## Related Conf42 talks

- [Swarming LLM Agents for Real-Time Market Insight in Cloud-Native Trading Systems](https://www.conf42.com/Kube_Native_2025_Kiran_Purushotham_trading_llm_insight) by Kiran Purushotham of JPMorgan Chase at Conf42 Kube Native 2025.
- [Securing High-Frequency Trading at Scale](https://www.conf42.com/DevSecOps_2025_Janardhan_Chejarla_trading_cloud_scale) by Janardhan Chejarla of Calypso Technology at Conf42 DevSecOps 2025, on the millisecond infrastructure he mentions.
- [Quantum-Accelerated Trading Systems](https://www.conf42.com/Quantum_Computing_2025_Ganesh_Marimuthu_quantum_trading_systems) by Ganesh Marimuthu at Conf42 Quantum Computing 2025, for the quantum future in more detail.

[Watch Sunny Guntuka's talk](https://www.conf42.com/Python_2025_Sunny_Guntuka_trading_algorithmic_python) or the [YouTube recording](https://youtu.be/NuSkiZr_FCc).

## Watch the talk

[Algorithmic Trading with Python: AI-Driven Techniques in Financial Markets](https://www.conf42.com/Python_2025_Sunny_Guntuka_trading_algorithmic_python) at Conf42 Python 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
