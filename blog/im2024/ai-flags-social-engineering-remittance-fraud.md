# When the customer authorises the fraud, the model has to notice

Conf42 Blog, 2026-12-10. https://www.conf42.com/blog/im2024/ai-flags-social-engineering-remittance-fraud

In short: Ndubuisi Obirije (Afriex) at Conf42 Incident Management 2024 on AI that flags social-engineering-driven payments in remittance fintech

The hardest payment fraud to stop is the one the real account holder approves. Ndubuisi Obirije, co-founder and CTO of the remittance app Afriex, used his Conf42 Incident Management 2024 talk to explain how social engineering turns customers into the delivery mechanism for fraud, and what happened when his team put AI on the problem: about 80% accuracy flagging social-engineering-driven transactions and more than $1 million in fraud stopped within a short deployment.

It is a short, broad talk. The first half sets out the threat and the industry numbers; the Afriex results come in one tight section, without much on the model itself.

## How does a social engineering payment fraud unfold?

He describes a four-stage cycle. Information gathering: phishing emails, data bought online about potential victims. Establishing a relationship: contact and trust-building, so nothing feels suspicious later. Exploitation: by now the victim is in the net without knowing it. Execution: the victim authorises the payment, to the fraudster's account or through a marketplace purchase.

For a remittance company, that last step is the problem. Credentials are correct, the device may be the customer's own, and the customer clicked approve. Rules built for stolen cards do not see it.

## Why the industry is betting on AI

The stats slide is a quick tour, with sources: the global fintech market at $340.1 billion with the AI segment at $44.08 billion (Fortune Business Insights, Statista); 72% of companies using AI in at least one business function (McKinsey); AI identity verification projected to save banks $900 million and 29 million hours of digital onboarding (Accenture); chatbots cutting the cost of user inquiries by up to 80% (Juniper Research). The scale of the problem is larger: $800 billion to $2 trillion is laundered globally each year.

## Which fraud types can AI help with?

Phishing and identity theft are the two he treats as the usual first steps. For phishing, machine learning looks at communication patterns, such as suspicious subject lines and content, and warns the user or the employer. For identity theft, AI-powered identity verification is the line of defence, and he thinks there is still a lot of room to improve it.

Beyond those come money muling (people, often unwitting, moving illicit funds through their own accounts), document forgery, account takeover and deepfake fraud with synthesised faces and voices. His point on deepfakes is that the same generative tools making fraud easier are also what will catch it.

## What did Afriex actually measure?

This is the section worth the click. Within less than three months of deploying AI detection for fraudulent activity, especially social engineering, Afriex saw roughly 80% accuracy in flagging such transactions and identified and prevented over $1 million in fraudulent transactions. "We've seen over 80 percent accuracy in flagging social engineering attempts, in our platform," Ndubuisi Obirije said at Conf42 Incident Management 2024.

The less flashy win is operational: fewer false positives and shorter investigations, because the compliance team now starts from transactions the system has already flagged, rather than from a raw queue. He frames the approach plainly: the team had already seen the patterns, and AI automates spotting them.

## Who gets targeted?

Everyone, he insists. Older adults (70+) are trusting and less familiar with technology; in the US they account for the highest losses from reported cybercrime. Younger adults have a bigger digital footprint. He cites a September 2023 survey of American adults in which three in ten had experienced financial fraud or cybercrime, with 35 to 54 year olds the most targeted at 36% and 18 to 34 year olds at 22%.

His takeaways: no one is immune, vulnerabilities differ by age group, awareness and education matter, and protection should be age-specific. Detection works best paired with customers who know what a scam looks like.

## Who should watch

Fintech engineers and fraud and compliance teams who want a framing for social engineering as an incident type, and a real-world data point from a remittance platform. If you want feature engineering or model details, the talk does not go there.

## Related Conf42 talks

- Giriprasad Manoharan on [AI fraud detection](https://www.conf42.com/Observability_2024_Giriprasad_Manoharan_ai_fraud_detection) at Conf42 Observability 2024.
- Samikya Reddy Balguri on [zero trust architecture for incident management](https://www.conf42.com/Incident_Management_2024_Samikya_Reddy_Balguri_41_zero_trust_cyber) at the same event.
- Sudhakar Kandhikonda on [fraud detection](https://www.conf42.com/Machine_Learning_2025_Sudhakar_Kandhikonda_fraud_detection) at Conf42 Machine Learning 2025.

[Watch Ndubuisi Obirije's talk](https://www.conf42.com/Incident_Management_2024_Ndubuisi_Obirije_30_ai_fraudulent_payments)

[Watch the talk on YouTube](https://youtu.be/rWQ-3-l2OMA).

## Watch the talk

[Impact of AI in detecting and monitoring fraudulent payments from social engineering](https://www.conf42.com/Incident_Management_2024_Ndubuisi_Obirije_30_ai_fraudulent_payments) at Conf42 Incident Management 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
