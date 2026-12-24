# Explain the chatbot's reasoning and users forgive its mistakes

Conf42 Blog, 2026-12-09. https://www.conf42.com/blog/devsecops2024/explain-the-chatbot-users-forgive-it

In short: Shradha Kohli (Salesforce) at Conf42 DevSecOps 2024 on LIME, SHAP and counterfactuals for chatbot transparency, tested with 150 users

A chatbot that shows its working gets more slack when it's wrong. At Conf42 DevSecOps 2024, Shradha Kohli, Senior Software Engineering Manager at Salesforce, presents research that applied three explainable AI (XAI) techniques, LIME, SHAP and counterfactual explanations, to chatbots and measured what happened to user trust. Her headline: trust rose by 35%, and users were 40% more forgiving of errors.

It's a compact research summary, around ten minutes, rather than an implementation walkthrough. Think of it as a map of the XAI toolbox with one study's results pinned to it.

## Why do chatbots need explaining?

Shradha's framing is the black box. Chatbots have been around since the 1960s, starting as rule-based pattern matchers with scripted replies. Modern ones run on deep neural networks and hold far more natural conversations, but they give no view into how they reached an answer. In healthcare or finance that opacity turns into hesitation: users who can't see the reasoning don't trust the response, and don't use the tool.

## Three ways to open the box

She walks through the three techniques at the level a practitioner needs to pick one:

- **LIME** (Local Interpretable Model-agnostic Explanations) builds a simple, interpretable stand-in model for a single response, so users can see which input words most influenced it.
- **SHAP** (SHapley Additive exPlanations) borrows Shapley values from game theory to assign each input feature an importance weight, at both the local and global level.
- **Counterfactual explanations** show how a small change to the input would change the output, which tells users where the decision boundary sits and how sensitive the bot is.

## What did the study measure?

The research involved around 150 users across demographics and three chatbot styles: retrieval-based, generative and hybrid, covering the range from FAQ bots to fully conversational systems. Explanations were scored on faithfulness (accuracy), stability (consistency across users) and comprehensibility (whether non-technical users understood them).

Each technique came with a catch. LIME explained individual responses well but struggled globally, so explanations could vary for similar inputs. SHAP gave the most detailed picture of feature importance across interactions, but its compute cost made it impractical, and its output confused non-technical users. Counterfactuals were the most intuitive for users and the hardest to generate under real-time demands.

## The numbers

The user-impact figures from the talk:

| Measure | Change |
|---|---|
| Trust in the chatbot | +35% |
| Understanding of the bot's reasoning | +48% |
| Willingness to engage with complex tasks | +27% |
| Error tolerance | +40% |
| Overall engagement | +31% |

The talk doesn't go into how these were measured beyond the 150-user study, so treat them as directional. Shradha was candid that the open problems are the practical ones: generating explanations without noticeable latency, balancing detail against comprehension, and the risk that an explanation itself exposes sensitive information or bias. Her summary at Conf42 DevSecOps 2024: "each technique brings its own pros and cons to the chatbot transparency".

## Where does the research go next?

She lists three directions: XAI methods that work for transformer architectures, which most current chatbots use; real-time adaptive explanations that adjust their level of detail to the user; and self-explaining chatbots that learn to explain themselves as they evolve.

## Who should watch

Product engineers and managers shipping chatbots into regulated or high-stakes domains who want a quick orientation on XAI options and their trade-offs. If you're after code or a production architecture, this isn't that talk; it's a short, readable briefing.

## Related Conf42 talks

- Abhishek Vajpayee and Rathish Mohan on [XAI for healthcare chatbots](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajpayee_Rathish_Mohan_healthcare_chatbot_transparency), from the same event.
- Saideepak Kandibanda on [trust, explainability and regulation](https://www.conf42.com/DevOps_2026_Saideepak_Kandibanda_trust_explainability_regulation) at Conf42 DevOps 2026.
- Abigail Haddad on [automated chatbot evaluation](https://www.conf42.com/Large_Language_Models_LLMs_2024_Abigail_Haddad_automated_evaluation_chatbot) at Conf42 LLMs 2024.

[Watch Shradha Kohli's talk](https://www.conf42.com/DevSecOps_2024_Shradha_Kohli_conversational_ai_trust)

[Watch the talk on YouTube](https://youtu.be/OFOCfcfD1tk).

## Watch the talk

[Building Trust in Conversational AI: The Role of Explainable AI in Enhancing Chatbot Transparency](https://www.conf42.com/DevSecOps_2024_Shradha_Kohli_conversational_ai_trust) at Conf42 DevSecOps 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
