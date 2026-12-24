# Homer imagined self-driving ships before anyone said AI

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/homer-imagined-self-driving-ships

In short: Vasco Veloso (ING Bank) at Conf42 Machine Learning 2022 on 2,800 years of AI in myth and fiction, and why explainability is the real lesson

Artificial intelligence is not a new idea, only a new name. Vasco Veloso, Senior Software Engineer at ING Bank, makes that case at Conf42 Machine Learning 2022 by walking from Homer's Iliad to the Terminator, and then lands somewhere far less mythical: biased training data and why explainable models matter.

It is a history-and-ideas talk, not a technical one. No code, no benchmarks. What it offers instead is perspective, which is rarer in a machine learning track than it should be.

## Was AI really invented in the 1950s?

Vasco's answer is no. The concept, he argues, has lived in our collective imagination for millennia; the field just gave it a label. His first exhibit is Hephaestus in the Iliad (8th century BC), whose furnaces know what he needs before he asks, and whose tripods walk themselves to the assembly of the gods and back. That is autonomous navigation, written down before the alphabet had settled.

The better example is the Odyssey, where the Phaeacian ships have no pilots and no rudders and simply know where their passengers want to go, mist or no mist.

"Almost 3000 years ago, Homer was imagining a fully autonomous sea vessel and a telepathic one at that," Vasco Veloso said at Conf42 Machine Learning 2022. His dry follow-up: today we have prototypes, and they are nowhere near that spec.

## From animated statues to training data

The tour moves on to 1754 and Condillac's Traité des Sensations, which imagines a statue with an empty soul that learns all human knowledge if you feed it one sensation at a time. Vasco draws the obvious line to how we train models today: feed in information piece by piece until the model has learned what it can. We have only built specialists, not the statue, but the principle holds up surprisingly well.

Chess runs through the whole story as humanity's favourite intelligence test. The 18th-century Mechanical Turk turned out to be a strong human player hidden in a box. Leonardo Torres Quevedo's 1912 automaton genuinely played, if only the king-and-rook versus king endgame, and always won. IBM's Deep Blue finished the job by beating Garry Kasparov in 1997. The reason for the obsession, as Vasco puts it, is that chess is too combinatorially large to brute-force with textbook game theory, so a machine winning at it meant something.

## Fiction keeps asking whether the machines will be kind

The middle of the talk is a reading list. Isaac Asimov's positronic robots bound by the three laws of robotics show that the fear of AI as a weapon is decades old. HAL 9000 in Arthur C. Clarke's 2001: A Space Odyssey defends itself against a crew that wants to unplug it. Skynet in The Terminator and the machines of The Matrix are the familiar catastrophes, and Daniel H. Wilson's Robopocalypse adds a program that suffocates its own creator before escaping into the internet.

Vasco is clear that not every fictional AI is a villain. His favourite is Marvin the Paranoid Android from The Hitchhiker's Guide to the Galaxy, who uses a tiny fraction of an enormous brain and found his most interesting conversation partner in a toaster. Ian McEwan's Machines Like Me, the Swedish series Äkta människor (Real Humans) and Philip K. Dick's Do Androids Dream of Electric Sheep? push the question the other way: if synthetic humans can be good, what rights do they have, and what makes us human at all?

## Where the history meets your model

The last third is the part engineers should not skip. Vasco brings the philosophy down to the algorithm level with two failures. During the 2020 lockdowns, an algorithm used to predict UK exam grades produced results skewed by where students lived and which school they attended, and was overturned in favour of teacher assessment. In the US, a healthcare risk model used past healthcare spending as a proxy for future need, and so underestimated risk for patients who had spent less, mostly Black patients according to Scientific American.

The idea behind each algorithm was sound; the data taught it something else. That leads to explainability, black-box versus white-box models, and his blunt point about datasets:

"Every single data set is biased because someone had to make a decision on which data was present there," Vasco Veloso said at Conf42 Machine Learning 2022. His concrete advice: if you are grading academic performance, a postcode has no business in the feature set, because the model will happily find the correlation.

## Who should watch

Anyone who wants a well-told history of AI as an idea, and teams that need a non-technical way to open the conversation about bias and explainability. If you want architecture diagrams, pick another talk from the event.

## Related Conf42 talks

- Lianne Potter on [bias, builders and history](https://www.conf42.com/Machine_Learning_2025_Lianne_Potter_bias_builders_history) at Conf42 Machine Learning 2025.
- Tempest van Schaik on [responsible AI in health](https://www.conf42.com/Machine_Learning_2021_Tempest_van_Schaik_Responsible_AI_in_Health) at Conf42 Machine Learning 2021.
- Jesus Saldana Gonzalez on why [machine learning won't put you out of a job](https://www.conf42.com/Machine_Learning_2022_Jesus_Saldana_Gonzalez_machine_learning_out_of_job) at the same event.

[Watch Vasco Veloso's talk](https://www.conf42.com/Machine_Learning_2022_Vasco_Veloso_ai_through_the_ages)

[Watch the talk on YouTube](https://youtu.be/ccE6gL2StMo).

## Watch the talk

[Artificial Intelligence through the ages](https://www.conf42.com/Machine_Learning_2022_Vasco_Veloso_ai_through_the_ages) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
