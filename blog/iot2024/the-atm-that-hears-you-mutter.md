# The ATM that hears you mutter is a feedback form nobody has to fill in

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/the-atm-that-hears-you-mutter

In short: Natalia Drazhnik (YCH Blue Digital Limited) at Conf42 Internet of Things (IoT) 2024 on IoT devices that collect customer feedback AI alone can't

Surveys arrive late, and only from the customers patient enough to fill them in. At Conf42 Internet of Things (IoT) 2024, Natalia Drazhnik, Product Owner at YCH Blue Digital Limited, takes the lessons from an AI social media monitoring platform she led and argues for the next step: IoT devices that pick up feedback while the customer is still standing at the machine, including the feedback they never meant to give.

It is a short, product-minded talk with two worked scenarios, both in banking. Expect concepts and a clear framework, not code.

## What did the social media platform teach her?

The starting point was brand reputation management. Surveys and focus groups are slow and expensive; social media is a free, constant stream of opinion that is massive, fragmented, multilingual and never stops. Her team built a platform that pulled from Twitter, Facebook and forums, ran sentiment and trend detection with NLP, and added a formula to price reputational risk in money, the unit stakeholders read first.

The results she reports: monitoring coverage went from 10% to 70%, and response time to critical incidents improved by over 60%.

She is just as clear about where the AI fell short. Sarcasm is the classic failure. Her example of text a model scores as praise: "Oh great, another amazing update." And the deeper limit: "AI alone can analyze, but can't interact," Natalia Drazhnik said at Conf42 Internet of Things (IoT) 2024. A model reading yesterday's posts can't ask a follow-up question or catch a problem while it is happening.

## Explicit feedback versus the kind you give by accident

The framework at the centre of the talk splits feedback in two:

- **Explicit**: the customer tells you, say a rating on a screen after a transaction. Clear, direct and rare, because most people skip it.
- **Implicit**: you observe it. How long someone stays on a screen, the same button pressed again and again, or the tone of voice behind "this ATM is great", which may well be sarcastic.

IoT is what makes the second kind collectable at scale: microphones, pressure-sensitive displays and interaction sensors turn a frustrated customer into a data point without asking them to fill in anything.

## Two scenarios: the smart ATM and the smart branch

In the first, an ATM fails to dispense cash and the customer mutters that it is useless. The machine's microphone and NLP categorise the frustration, sensors log the repeated button presses, and AI joins that with transaction data to find patterns, for example slow responses at peak hours. The bank learns which machines underperform and schedules maintenance or software updates for those specific ATMs.

In the second, kiosks in a bank office help with transactions and loan applications. A customer asks why it is taking so long, or taps the screen harder than any screen deserves. Voice, gesture and touch analysis flag the frustration and tie it to a specific process, such as loan application delays, so the kiosk can offer a fix on the spot and managers can see which flows need a redesign.

## What makes it hard?

She lists three challenges without pretending they are small. Data integration: IoT feedback has to be joined with existing feedback tools and CRMs that speak different formats. Privacy: people may not enjoy being recorded by an ATM, so businesses have to say clearly what they collect and why, and comply with regulation. Adoption: if the device is awkward, customers avoid it.

The opportunities on the other side are continuous feedback instead of periodic surveys, a closed loop where the system responds while the customer is still there, and predictive feedback: spotting dissatisfaction before anyone complains.

## Who should watch

Product owners and CX teams in banking or retail who already run sentiment analysis and wonder what physical devices add. Engineers looking for an architecture will find the scenarios useful as a requirements sketch, but the talk stops before implementation.

## Related Conf42 talks

- Vishal Khadake on [NLP sentiment analysis for incident management](https://www.conf42.com/Incident_Management_2024_Vishal_Khadake_49_nlp_sentiment_language).
- Elena Budnik on [IoT and CRM integration for proactive customer service](https://www.conf42.com/Internet_of_Things_IoT_2024_Elena_Budnik_crm_service), from the same event.
- Sai Krishna Paladugu on [IoT-enabled self-service kiosks](https://www.conf42.com/Internet_of_Things_IoT_2024_Sai_Krishna_Paladugu_kiosk_ios).

[Watch Natalia Drazhnik's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Natalia_Drazhnik_sata_decisions_smarter_system)

[Watch the talk on YouTube](https://youtu.be/vADfUR2B2Bg).

## Watch the talk

[From Data to Decisions: Bridging AI and IoT for Smarter System](https://www.conf42.com/Internet_of_Things_IoT_2024_Natalia_Drazhnik_sata_decisions_smarter_system) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
