# Explain the chatbot's reasoning and users forgive its mistakes 40% more

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/explainable-chatbots-get-forgiven-more

In short: Shradha Kohli (Salesforce) at Conf42 Internet of Things (IoT) 2024 on a 150-user study of LIME, SHAP and counterfactuals for chatbot transparency

A chatbot that shows its reasoning gets forgiven for its mistakes. At Conf42 Internet of Things (IoT) 2024, Shradha Kohli, Engineering Management at Salesforce, presents a study that applied three explainable AI techniques, LIME, SHAP and counterfactual explanations, to three chatbot architectures and tested them on around 150 users. With explanations, comprehension rose 48% and error tolerance 40%.

It is a compact research summary. The IoT angle in the title is light; the substance is chatbot transparency, which applies to any conversational interface, smart speakers included.

## Why do chatbots need explaining at all?

Kohli traces the arc from 1960s pattern-matching bots to machine learning and NLP systems that understand context and generate human-like replies. The more capable they get, the more they behave as black boxes, and that opacity hurts trust, accountability, and the team's ability to improve the system. Unexpected answers and biased decisions are hard to fix when nobody can see why the model chose them.

## Three ways to open the box

The study used three well-known methods:

- **LIME** (local interpretable model-agnostic explanations) builds a local linear approximation of the model's behaviour by perturbing inputs and watching outputs. It explains one response at a time.
- **SHAP** (Shapley additive explanations) uses game theory to give a unified measure of feature importance, both globally and locally, so it shows patterns across many interactions.
- **Counterfactual explanations** find the smallest change to the input that would produce a different output, which tells users which words actually drove the decision.

Each was applied to three models: a retrieval-based model, a generative transformer model and a hybrid. The evaluation used faithfulness, stability and comprehensibility, in three stages: model selection, applying one XAI method, then evaluating the results.

## What changed for users?

The headline numbers, as Kohli reported them: comprehension up 48%, error tolerance up 40%, use of chatbots for complex tasks such as healthcare or finance up 27%, overall trust up 35% and engagement up 31%.

The qualitative finding is the more interesting one. Participants felt more confident in the bot and were more likely to forgive occasional errors once they could see the reasoning. "This whole black box sort of became a white box to them," Shradha Kohli said at Conf42 Internet of Things (IoT) 2024. Without explanations, users had little idea why the bot answered the way it did and little patience when it got things wrong.

Each technique earned its place. LIME was good at explaining individual responses, SHAP at showing feature importance across conversations, and counterfactuals at revealing how sensitive a response was to small input changes.

## The catches

Kohli doesn't oversell it. Generating thorough explanations in real time adds latency, which a chat interface can't hide. Explanations have to be pitched at the user: too technical and non-technical people learn nothing. And not every technique suits every architecture, so model choice and XAI method go together.

There is an ethics trade-off as well: transparency must not leak sensitive details of the model or its training data, and explanations themselves must not reinforce stereotypes. For developers, the benefit is practical: XAI insights help find biases, improve response accuracy and make debugging cheaper over the life of the system.

Her pointer for future work is transformer-scale models, where she suggests hierarchical explanations, from individual attention weights up to higher-level semantic representations.

## Who should watch

Teams shipping a conversational interface in a domain where users need to trust the answer, such as finance, healthcare or support. It is a good quick primer if you know the names LIME and SHAP but haven't seen them compared on chatbots. The study details beyond the metrics are thin, so treat the numbers as directional.

## Related Conf42 talks

- Shradha Kohli's [talk on the same study](https://www.conf42.com/DevSecOps_2024_Shradha_Kohli_conversational_ai_trust) at Conf42 DevSecOps 2024.
- Abhishek Vajpayee and Rathish Mohan on [explainable AI for healthcare chatbots](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajpayee_Rathish_Mohan_healthcare_chatbot_transparency).
- Abigail Haddad on [automated evaluation for RAG chatbots](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot).

[Watch Shradha Kohli's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Shradha_Kohli_ai_interface)

[Watch the talk on YouTube](https://youtu.be/4QlclkePPHQ).

## Watch the talk

[Leveraging Explainable AI for Trustworthy Conversational Interfaces in IoT Ecosystems](https://www.conf42.com/Internet_of_Things_IoT_2024_Shradha_Kohli_ai_interface) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
