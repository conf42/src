# AI fraud detection cuts false positives by 60%, and regulators are catching up

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/ai-fintech-fraud-false-positives

In short: Sudeep Meduri (Google) at Conf42 Internet of Things (IoT) 2024 on AI across fintech, from fraud detection and robo-advisors to compliance and bias

Rules-based fraud detection is rigid, slow to adapt, and wrong often enough to annoy the customers it protects. At Conf42 Internet of Things (IoT) 2024, Sudeep Meduri, Senior Software Engineer at Google, surveys how AI has changed financial services, starting with fraud detection, where he cites a 60% drop in false positives and a 50% rise in true positives, then moving through personalisation, algorithmic trading, compliance, and the regulation that is coming for all of it.

It is a broad survey talk with well-known industry examples, not a system walkthrough. Despite the title, IoT barely appears; the subject is AI in fintech.

## Why does fraud detection come first?

Because it is where AI made the clearest gains. Traditional systems relied on fixed rules; ML models find anomalies in huge volumes of transactions and keep learning as fraudsters change tactics. His slides add that models track over 100 behavioural patterns in real time. The result he reports: false positives down by over 60%, true positives up by almost 50%. Fewer false alarms means fewer legitimate customers getting their card blocked at the till, which is what builds trust in digital finance.

His best-known example is about documents rather than fraud: JPMorgan's COiN system reviews 12,000 commercial loan agreements in seconds, work that had taken 360,000 hours.

## Personal finance at robo-advisor prices

The personalisation section is about scale. By analysing spending habits, income patterns and financial goals, AI tailors banking advice to each customer. Robo-advisors such as Wealthfront and Betterment offer portfolio management that used to be reserved for high-net-worth clients at a much lower cost, and ML can build portfolios around individual risk appetite and ESG preferences. Bank of America's Erica is his example of a digital assistant that guides users through complex tasks.

## Trading in milliseconds

In markets "where even milliseconds matter," as Meduri says, deep learning models forecast trends from historical prices, volumes and news feeds, and execution algorithms read liquidity and the order book to minimise cost and market impact. Citadel is his example of a firm that invested heavily in AI for its edge.

## Compliance is the sleeper use case

The section most relevant to engineering teams is RegTech. "AI powered compliance tech solutions can automate a lot of the data collection, processing, and analysis tasks, reducing manual effort and also errors," Sudeep Meduri said at Conf42 Internet of Things (IoT) 2024. ML models track rule changes across jurisdictions and interpret what they mean, and predictive analytics flags compliance risks before they turn into findings. Back-office NLP pulls key fields out of unstructured financial documents, and chatbots take the 24/7 queries.

## What could go wrong?

Meduri gives the risks real space:

- **Privacy and security**: GDPR and similar rules, plus the cybersecurity needed to keep customer trust.
- **Algorithmic bias**: unfair outcomes in credit approvals and loan decisions, which need diverse training data and regular audits.
- **Explainability**: models have to justify decisions to users and to regulators.

On regulation he expects algorithmic accountability to become a mandate, so institutions must explain how AI decided; stricter data privacy rules for financial data; tighter data localisation laws that keep data inside national borders; and ethical guidelines on top. Regulators, he notes, face the hard job of keeping pace with the technology without killing innovation.

## Who should watch

Engineers moving into fintech who want a one-sitting map of where AI is used and which regulatory pressures will shape their designs. People already building fraud or trading systems will know the examples; the regulatory outlook is the part worth their time.

## Related Conf42 talks

- Sudeep Meduri on [AI in fintech for DevSecOps](https://www.conf42.com/DevSecOps_2024_Sudeep_Meduri_ai_fintech_security) at Conf42 DevSecOps 2024.
- Andrei Alekseev on [AI in fintech support, fraud and trading](https://www.conf42.com/Internet_of_Things_IoT_2024_Andrei_Alekseev_ai_fintech_financial), from the same event.
- Adhikar Babu on [a product manager's take on AI in fintech](https://www.conf42.com/Machine_Learning_2024_Adhikar_Babu_product_manager_aification).

[Watch Sudeep Meduri's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Sudeep_Meduri_ai_fintech)

[Watch the talk on YouTube](https://youtu.be/F0gPR6grbFQ).

## Watch the talk

[The Convergence of AI and IoT in Fintech: Revolutionizing Security, Personalization, and Compliance](https://www.conf42.com/Internet_of_Things_IoT_2024_Sudeep_Meduri_ai_fintech) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
