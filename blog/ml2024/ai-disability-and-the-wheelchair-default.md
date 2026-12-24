# Ask an image model for a disabled person and you get a wheelchair

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/ai-disability-and-the-wheelchair-default

In short: Emmanuelle Aboaf (SHODO) and Thanh Lan Doublier at Conf42 Machine Learning 2024 on how AI helps disabled people daily and where its biases shut them out

Ask an image generator for a disabled person in a realistic environment and you get a wheelchair, almost every time. At Conf42 Machine Learning 2024, Emmanuelle Aboaf, a .NET developer at SHODO, and Thanh Lan Doublier, a machine learning engineer, explained why that default is wrong, where it comes from in an ordinary data science project, and which AI tools genuinely change their days. Both speakers are deaf, and Thanh Lan uses a wheelchair, so this is a talk from users, not about them.

Their answer to the title question is both: AI is already part of how they work, and the same statistics that make it useful push minorities to the edge of the distribution.

## How common is disability, and how visible?

Their overview starts with scale: about 1 billion people, roughly 15% of the world population. Then the part most teams get wrong. Emmanuelle Aboaf said at Conf42 Machine Learning 2024: "Did you know that 80% of disabilities are not immediately visible." She fact-checks her own figure on stage (another common claim is 50%), and the conclusion holds either way: most disabilities are invisible, deafness included. Their families of disability cover physical, sensory, cognitive, intellectual and disabling illnesses such as endometriosis or multiple sclerosis.

## Where does the wheelchair bias come from?

Thanh Lan walks through a realistic project: generate advertising images of disabled people, with no in-house dataset, so scrape a search engine. The search results are mostly wheelchairs, and so is the model trained on them. Their slides put wheelchair users at about 3% of the disabled population. The images from Microsoft Designer they show also skew toward one type of person, and a test by Jeremy Andrew Davis of AI images of autistic people produced faces that all looked alike, and sad.

She calls it a cognitive bias with two costs: the wheelchair becomes the definition of disability, and everyone else gets erased from the data.

## Which steps of an ML project let bias in?

The useful part for practitioners is a walk through the pipeline, one step at a time:

- **Framing and metrics**: decide which error hurts more. In disease detection a false negative is worse than a false positive; for a marketing email it barely matters.
- **Exploratory data analysis**: outliers get treated as noise. In a dataset of typical software engineers, two deaf women developers, one in a wheelchair, look like outliers, and a recruitment model that drops them does real harm.
- **Evaluation**: a sign language model trained and tested on American Sign Language scores well, then fails in France, where people use French Sign Language. Good validation numbers, wrong context.
- **Production**: drift means retraining, and interaction with users can make a model more biased over time, so the exploratory phase has to be redone on production data.

## Which AI tools actually help?

Emmanuelle uses automatic captions every day and is clear about their limits: in a video call she still lip-reads, listens through her implants and reasons from context to repair the errors, which is exhausting. Uploaded videos should get captions checked by a human. Other tools they cite: Microsoft Seeing AI, which describes the surroundings like a talking camera; Be My Eyes and its GPT-4-based Virtual Volunteer, with the open question of whether blind users can blindly trust it; Signer.ai and Signapse for sign language; Oticon hearing aids that reduce ambient noise; Mintt fall detection; and Rango, a smart white cane.

They also cover the failures. The Eliza chatbot case, in which a man in Belgium took his own life after conversations with it, is the darkest example. The everyday ones: sound recognition with so many false positives it gets switched off, and asking ChatGPT to make a site accessible, which did not work well. Overlay tools do not fix accessibility either; you have to work on the code yourself.

Their closing principle is "nothing about us without us": design and evaluate with disabled people, and hire them. As they put it: "Your users are varied, so it's important that the diversity exists."

## Who should watch

ML engineers who build datasets or evaluation suites, product teams shipping captioning or vision features, and anyone who has never tested their product with a deaf or blind user. The transcript is rough in places (two deaf speakers on automatic captioning, which proves their point), but the argument is clear and the examples are specific.

## Related Conf42 talks

- Cam Beaudoin on [the disability inclusion revolution](https://www.conf42.com/Site_Reliability_Engineering_2023_Cam_Beaudoin_disability_inclusion_revolution) at Conf42 SRE 2023.
- Vignesh Kuppa Amarnath on [AI accessibility support for cognitive disabilities](https://www.conf42.com/Machine_Learning_2025_Vignesh_Kuppa_Amarnath_accessibility_support_cognitive) at Conf42 Machine Learning 2025.
- Gian Wild on why [accessibility is easier than you think](https://www.conf42.com/JavaScript_2025_Gian_Wild_accessible_easier_than) at Conf42 JavaScript 2025.

[Watch Emmanuelle Aboaf and Thanh Lan Doublier's talk](https://www.conf42.com/Machine_Learning_2024_Emmanuelle_Aboaf_Thanh_Lan_Doublier_ai_inclusion_exclusion)

[Watch the talk on YouTube](https://youtu.be/Ei_5jaoohWc).

## Watch the talk

[AI and Disability: Inclusion or Exclusion?](https://www.conf42.com/Machine_Learning_2024_Emmanuelle_Aboaf_Thanh_Lan_Doublier_ai_inclusion_exclusion) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
