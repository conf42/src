# Conf42 Machine Learning 2023: vectors, pipelines and the engineer's morning

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/conf42-machine-learning-2023-roundup

In short: Conf42 Machine Learning 2023 roundup - 13 talks on vector databases, MLOps experience, Airflow, edge ML, Polars, LLM reasoning and cascaded vision models

[Conf42 Machine Learning 2023](https://www.conf42.com/ml2023) went out on May 18, 2023 with 13 talks, a few months into the ChatGPT era, and you can see the moment in the lineup. Two talks explained vector databases from scratch, one surveyed how to get large language models to reason, and the rest were a useful reminder that most machine learning work still happens in pipelines, dataframes and the daily routine of the people who keep models running.

Every talk is on the [event page](https://www.conf42.com/ml2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrA5sw0GIZ7Ib-Re1U38sSyx).

## What is a vector database, and why now?

[Zain Hasan](https://www.conf42.com/Machine_Learning_2023_Zain_Hasan_vector_databases) of Weaviate gave the event's clearest demo: search 100,000 Wikipedia paragraphs for the string fast animal and get nothing, ask a vector database for the concept and get a gazelle, a cheetah and a bobcat. From there he covered embedding, indexing at billions of objects, and why vector stores became the memory layer that feeds LLMs their context.

[Daniel Svonava](https://www.conf42.com/Machine_Learning_2023_Daniel_Svonava_vector_ops_embeddingpowered_apps) of Superlinked picked up where the intro stops, with vector ops: which features of an app benefit from being vector powered, why words lose resolution that vectors keep, and what it takes to run embedding-powered search and recommendations in production rather than in a notebook.

## Can a language model actually reason?

[Logesh Kumar Umapathi](https://www.conf42.com/Machine_Learning_2023_Logesh_Kumar_Umapathi_reasoning_planning_abilities_language_models) of Saama Technologies toured about a dozen papers on eliciting reasoning, from chain-of-thought prompting and fine-tuning to iterative refinement and agents that call tools. The thread through all of it: a 175-billion-parameter model can fumble a toy letter puzzle, so play to its strengths and hand the arithmetic to something else.

[Gaurab Patra](https://www.conf42.com/Machine_Learning_2023_Gaurab_Patra_generative_ai_crowdsourced_interactivity) of Flurgo made the founder's case that generative AI, GANs and language models together, will make interactive content cheap enough to become the next mainstream format, and demoed a gamified startup idea validator built from generated images and GPT-4.

## MLOps is a user experience problem

[Noa Goldman](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience) of Dagshub spent her talk on a question tool debates skip: what should building a model feel like for the ML engineer? Her product manager's answer was to map flows instead of choosing features, from versioned data to simple deploys, because the hardest part of the job is keeping everything up to date.

[Tamara Janina Fingerlin](https://www.conf42.com/Machine_Learning_2023_Tamara_Janina_Fingerlin_orchestrating_workflows_apache_airflow) of Astronomer placed ML orchestration where machine learning, DevOps and data engineering overlap, then walked a data-driven ML pipeline end to end in Apache Airflow. [Alejandro Cantos](https://www.conf42.com/Machine_Learning_2023_Alejandro_Cantos_introduction_mlops_edge) of Barbara argued that the cloud is broken for some workloads, too dependent on the internet, too slow and too costly, and that MLOps at the edge, driven by latency, bandwidth, privacy and security, is where AI meets the factory floor.

## Put the model next to the data

Two talks moved inference to where the data already lives. [Akmal Chaudhri](https://www.conf42.com/Machine_Learning_2023_Akmal_Chaudhri_webassembly_indatabase_ml) of SingleStore set up a WebAssembly development environment and ran machine learning inside the database, demoed on the Large Movie Review dataset. [David Kjerrumgaard](https://www.conf42.com/Machine_Learning_2023_David_Kjerrumgaard_event_streaming_apps_java_microservices) of StreamNative did the same for streams: a Pulsar Function in Java bundles an NLP library and scores the sentiment of every tweet as it arrives, with no separate Flink cluster.

[Matt Harrison](https://www.conf42.com/Machine_Learning_2023_Matt_Harrison_polars_optimized_dataframe_library) of MetaSnake took a US fuel economy dataset through Polars and made a style argument with a performance payoff: write one long chain, because chaining reads better and hands the lazy query planner everything it needs to skip work. Reach for apply only when you have run out of better ideas.

## Models in the field

The applied talks were short and concrete. [Argo Saakyan](https://www.conf42.com/Machine_Learning_2023_Argo_Saakyan_cascade_models_computer_vision_accuracy_performance) showed how a camera seeing more than 2 million frames a day turns a tiny false positive rate into constant fake alarms, and how a fast high-recall detector cascaded into a picky crop classifier fixes it without losing speed. [Abhiram Ravikumar and Jaspal Singh Jhass](https://www.conf42.com/Machine_Learning_2023_Abhiram_Ravikumar_Jaspal_Singh_Jhass_data_to_discovery_clustering_bertopic_top) of Collinson ran BERTopic over Amazon Alexa reviews and took apart HDBSCAN, the clustering step that earns its place by not forcing every point into a topic.

[Yogesh Seenichamy](https://www.conf42.com/Machine_Learning_2023_Yogesh_Seenichamy_ml_healthcare) of State Farm closed the healthcare angle with a beginner-friendly Keras network in Google Colab that predicts heart disease from routine patient records at about 79% accuracy, and was candid about the choices behind it.

## Sponsors and what came next

Thanks to newsletter partner [unpack.tech](https://www.unpack.tech/) and media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/) and [bpb online](https://bpbonline.com/).

The series returned as [Conf42 Machine Learning 2024](https://www.conf42.com/ml2024) on May 30, 2024, by which time nobody needed the fast animal demo explained twice.
