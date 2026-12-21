# Conf42 Machine Learning 2022: labels, drift and the model nobody watches

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/machine-learning-2022-roundup-labels-drift-vectors

In short: The Conf42 Machine Learning 2022 roundup - 13 talks on data labelling, silent model failures, vector search, transformers, ML security and real deployments

[Conf42 Machine Learning 2022](https://www.conf42.com/ml2022) went out online on May 19, 2022 with 13 talks in three tracks: getting started, tools and lessons learned. The common thread was that the model is rarely the hard part. The data you label it with, the monitoring you forget to build after launch and the pipeline an attacker can reach are where projects actually live or die. The event landed just before transformers and vector databases became everyone's dinner-table topic, which makes several of these talks read like early field notes.

All the talks are on the [event page](https://www.conf42.com/ml2022) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrCKHYEdKrotWJB_vcly8hxs).

## Will machine learning take my job?

[Jesus Saldana Gonzalez](https://www.conf42.com/Machine_Learning_2022_Jesus_Saldana_Gonzalez_machine_learning_out_of_job) of Globant opened with the question every keynote gets asked in the corridor. His answer: no, but it will change the work. He walked through GitHub Copilot generating code and models generating media, and argued for augmented intelligence, where people use AI to extend what they do and the new skill is understanding how the algorithms reason.

[Vasco Veloso](https://www.conf42.com/Machine_Learning_2022_Vasco_Veloso_ai_through_the_ages) of ING Bank took the long view: autonomous tripods and a self-steering ship in Homer, roughly 3,000 years ago, then Condillac's thought experiment about a statue given one sense at a time. AI, he argued, has lived in our collective imagination far longer than in our data centres. [Felice Pescatore](https://www.conf42.com/Machine_Learning_2022_Felice_Pescatore_intelligent_business_agility_ai) of Inspearit brought the organisational angle with Intelligent Business Agility: use the data a company already collects to bridge strategy and execution, built on two principles, being empowering and inclusive, and being data driven.

## Labelled data is the real product

[Johannes Hotter](https://www.conf42.com/Machine_Learning_2022_Johannes_Hotter_greenfield_brownfield_data_labeling) of Kern split labelling into two jobs. Greenfield means starting from nothing, where weak supervision combines several heuristics into labels and pretrained embeddings help find representative samples. Brownfield means you already have training data, and it's messy, so confident learning estimates how large the error rate in your labels actually is. A useful detail: labelling can use data that won't exist at inference time, because you label to build, not to serve.

[Aditi Ramaswamy and Anisha Biswaray](https://www.conf42.com/Machine_Learning_2022_Aditi_Ramaswamy_Anisha_Biswaray_dont_waste_data) of Lob made the same point from the other end: the data was already there and nobody had looked at it. Lob had records of the mail pieces it sends through a USPS network covering nearly 42,000 destination zip codes, each piece generating up to 105 operation codes. A two-day hackathon project trained a model on entry and exit scans and questioned how mail should be routed to print partners.

## Models fail quietly

[Wojtek Kuberski](https://www.conf42.com/Machine_Learning_2022_Wojtek_Kuberski_detect_silent_failures_ml_models) of NannyML gave the talk most production teams should watch twice. Models degrade through data drift and concept drift, but data drift alone doesn't always hurt performance, so alerting on drift gives you noise. Ground truth usually arrives late or never, which means performance has to be estimated, and drift detection (univariate first, multivariate when that misses things) becomes the tool for explaining a drop, not for detecting one.

## Search by meaning, and models off the shelf

[Laura Ham](https://www.conf42.com/Machine_Learning_2022_Laura_Ham_build_search_application_vector_search_engine_weaviate) of SeMI Technologies demoed Weaviate live: a vector search engine that finds information hidden in unstructured text, where a keyword engine needs exact terms. [Julien Simon](https://www.conf42.com/Machine_Learning_2022_Julien_Simon_hugging_face) of Hugging Face framed transformers and transfer learning as the fix for an industry where, by the figure he quoted, over 80% of data science projects never reach production. His demo ran voice queries over financial documents with off-the-shelf models and no training at all. His checklist was refreshingly unglamorous: find a pretrained model that fits the business problem, pick a KPI that proves success, and watch prediction latency.

## Computer vision on the factory floor and the roof

[Mohsin Khan](https://www.conf42.com/Machine_Learning_2022_Mohsin_Khan_product_defect_detection_computer_vision) of AWS built a serverless defect detection pipeline around Amazon Lookout for Vision, with process engineers feeding corrections back. [Andrew Knight](https://www.conf42.com/Machine_Learning_2022_Andrew_Knight_visual_ai_testing) of Applitools pointed visual AI at UIs instead of widgets, catching the differences that both locator-based scripts and human testers miss. [Harika Chebrolu](https://www.conf42.com/Machine_Learning_2022_Harika_Chebrolu_ai_help_energy_Industry_accelerate_smart_green_transition) of Red Hat used image segmentation to score rooftops for solar panels, aimed at a market where sales costs can eat 30% to 40% of a project.

## Pipelines are infrastructure, and an attack surface

[Karan Singh](https://www.conf42.com/Machine_Learning_2022_Karan_Singh_edgetocore_data_pipeline_kubernetes_smart_city) of Red Hat deployed an edge-to-core smart city pipeline on Kubernetes with Ansible doing the heavy lifting, plus Superset for the dashboards. [Joshua Arvin Lat](https://www.conf42.com/Machine_Learning_2022_Joshua_Arvin_Lat_hacking_securing_systems_environments) of NuWorks Interactive Labs, author of the Machine Learning with Amazon SageMaker Cookbook, reminded everyone that the frameworks, notebooks and services an ML team adopts are all things an attacker can reach, and walked through how ML environments get hacked and the layers that protect them.

## Thanks to the sponsors

[Globant](https://bit.ly/3pYFWRA) was the gold sponsor, with [Inspearit](https://inspearit.it/), [NannyML](https://github.com/NannyML/nannyml), [Hugging Face](https://huggingface.co/inference-api) and [Kern.ai](https://www.kern.ai/) as silver sponsors, each of them also on stage. Media partners included [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/) and [AWS](https://aws.amazon.com/).

The full lineup is on the [Conf42 Machine Learning 2022 page](https://www.conf42.com/ml2022). The series continued three weeks later with [Conf42 SRE 2022](https://www.conf42.com/sre2022), where the monitoring arguments moved from models to whole systems.
