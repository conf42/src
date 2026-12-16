# Conf42 Python 2024: streams without the JVM, codemods and the 1,700-CVE base image

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/python-2024-roundup-streaming-security-llms

In short: The Conf42 Python 2024 roundup - 32 talks on streaming data, Python security, LLM apps and research, the language itself, and code that stays maintainable.

[Conf42 Python 2024](https://www.conf42.com/python2024) went out on February 29, the one date that only comes round every four years, with 32 talks. The running theme was Python moving into places that used to belong to other languages: stream processing without a JVM, Wasm functions, NiFi processors, robot arms and sandboxes for business rules. Around it, the day covered what keeps Python code safe and maintainable once it gets there. Speakers came from Amazon Prime Video, TikTok, ByteDance, Novartis, Cloudera, InfluxData, Quix, Astronomer, Cloudinary, Fermyon, Pixee, Xebia, SLB, Metis and more.

## Can Python own the data pipeline?

[Tomas Neubauer](https://www.conf42.com/Python_2024_Tomas_Neubauer_dataframes_process_streaming_data) of Quix pitched streaming DataFrames: stream processing for Python developers, minus the JVM and the jar files. His colleague [Tun Shwe](https://www.conf42.com/Python_2024_Tun_Shwe_sketching_algorithms_big_data) explained sketching algorithms, which trade a little accuracy for a lot of speed and memory. [Tim Spann](https://www.conf42.com/Python_2024_Tim_Spann_apache_nifi_2_processors) of Cloudera showed NiFi 2.0 finally letting Python processors into the flow, and teamed up with [Karin Wolok](https://www.conf42.com/Python_2024_Karin_Wolok_Tim_Spann_nifi__kafka_risingwave_iceberg_llm) of Project Elevate to push stock ticks through Kafka, RisingWave and Iceberg on a laptop.

[Anais Dotis-Georgiou](https://www.conf42.com/Python_2024_Anais_DotisGeorgiou_apache_flight_influxdb) of InfluxData showed three ways to pull Arrow tables out of InfluxDB 3 and why open formats matter: "When you contribute to these upstream projects, then so many other tools benefit from it," Anais Dotis-Georgiou said at Conf42 Python 2024. [Tom Levy](https://www.conf42.com/Python_2024_Tom_Levy_data_refinement_sql_csv) ran plain SQL with Polars on a CSV bigger than RAM, and [Tamara Janina Fingerlin](https://www.conf42.com/Python_2024_Tamara_Janina_Fingerlin_frameworks_apache_airflow_pipelines) of Astronomer reminded everyone that Airflow DAGs are Python, so test them like Python. [Santosh Nikhil Kumar](https://www.conf42.com/Python_2024_Santosh_Nikhil_Kumar_api_design_scalable_distributed_systems) of ByteDance added four API habits that keep data-heavy systems from doing work twice.

## How safe is your Python, really?

[Marco Verleun](https://www.conf42.com/Python_2024_Marco_Verleun_prove_safety_software) of i-share built the same Python app on three base images and got anywhere from one known CVE to about 1,700, which is a strong argument for checking your `FROM` line before your code. [Dan D'Avella](https://www.conf42.com/Python_2024_Dan_DAvella_writing_python_codemods_fun_profit) of Pixee went after the backlog of findings nobody fixes: "a code mod is code that is capable of changing or updating other code," Dan D'Avella said at Conf42 Python 2024, and Codemodder writes the fix your scanner reported a year ago.

[Zhiya Zang](https://www.conf42.com/Python_2024_Zhiya_Zang_sandbox_dynamic_rule_execution) of TikTok described a Python sandbox for dynamic business rules, including the import that ate the disk. [Ukanah Dean](https://www.conf42.com/Python_2024_Ukanah_Dean_python_security_best_practices_protecting_common_vulnerabilities) of Khalide covered the basics, starting with salting your password hashes, and [Petr Emelianov](https://www.conf42.com/Python_2024_Petr_Emelianov_nextgeneration_multiparty_computation) of Bloomtech showed multi-party computation letting two banks score a client without sharing data.

## LLM apps and the research behind them

[Joshua Arvin Lat](https://www.conf42.com/Python_2024_Joshua_Arvin_Lat_Sophie_Soliven_power_augmented_generation_ai) of NuWorks Interactive Labs, with Sophie Soliven, noted that an LLM app takes a day and a good RAG app takes longer. [Darya Petrashka](https://www.conf42.com/Python_2024_Darya_Petrashka_unlock_power_llm_build_huggingface_agent) of SLB built a Hugging Face agent, an LLM that writes a few lines of Python and runs them. [Duncan Blythe](https://www.conf42.com/Python_2024_Duncan_Blythe_superduperdb_database) of SuperDuperDB wanted models to live next to your rows, and [Deepak Karunanidhi](https://www.conf42.com/Python_2024_Deepak_Karunanidhi_neural_language_processingi_healthcare) of Novartis traced adverse drug event detection in tweets from BERT ensembles to prompts, where missing an anomaly is the one unacceptable outcome.

On the research side, [Boluwatife Ben-Adeola](https://www.conf42.com/Python_2024_Boluwatife_BenAdeola_python_cutting_edge_language_model_research), an independent AI researcher, asked whether you can copy a concept such as "opposite" out of one model context and paste it into another. [Jayram Palamadai](https://www.conf42.com/Python_2024_Jayram_Palamadai_visual_generative_AI) explained how diffusion models work and where they still fail, and [Sharon Yelenik](https://www.conf42.com/Python_2024_Sharon_Yelenik_personalizing_images_aipowered_features) of Cloudinary turned AI image features into delivery URL parameters.

## Models that are honest about their doubts

[Salman Saeed Khan](https://www.conf42.com/Python_2024_Salman_Saeed_Khan_probabilistic_programming) of Afiniti Europe Technologies made the case for probabilistic programming: conventional models give one answer and say nothing about how much to trust it. [Ivan Popov](https://www.conf42.com/Python_2024_Ivan_Popov_speed_accuracy_model_development) of Abound found that a slow model is usually slow before the data reaches it, and [Gustavo Amigo](https://www.conf42.com/Python_2024_Gustavo_Amigo_cloud_infrastructure_optimization) of Amazon Prime Video tuned AWS autoscaling in a notebook instead of in production.

## Python, the language

[Dmitrii Ivashchenko](https://www.conf42.com/Python_2024_Dmitrii_Ivashchenko_latest_features_python_312) of MY.GAMES covered Python 3.12 in one sitting, from the new `type` statement to a GIL per interpreter. [Chaur Wu](https://www.conf42.com/Python_2024_Chaur_Wu_functor_zoo) explained functors with dots and arrows and no maths degree required, the friendliest category theory talk you are likely to find.

## Code you can still change next year

[Alex Sharypov](https://www.conf42.com/Python_2024_Alex_Sharypov_improve_application_code_quality) of Playrix warned against overengineering: a stats API with a few dozen requests a day does not need a message bus. [Adam Furmanek](https://www.conf42.com/Python_2024_Adam_Furmanek_lessons_learned_maintaining_sdk_in_python) of Metis shared three generations of an SDK and the lesson they paid for, that the less code you own, the less breaks. [Hazel Andrea Saenz Giron](https://www.conf42.com/Python_2024_Hazel_Andrea_Saenz_Giron_resilient_applications_serverless) of Cognits put hexagonal architecture inside a Lambda so swapping DynamoDB stops hurting, and [Andre Santos](https://www.conf42.com/Python_2024_Andre_Santos_work_smarter_python_repetitive_tasks) of Bookeepers Solutions wrote bots for the copy-paste work nobody should do by hand.

## Python everywhere else

[Sohan Maheshwar](https://www.conf42.com/Python_2024_Sohan_Maheshwar_serverless_webassembly_app_spin) of Fermyon went from Python to a deployed Wasm function in four Spin commands. [Ivan Chiou](https://www.conf42.com/Python_2024_Ivan_Chiou_virtualphysical_ros_python_threejs) of PAIA built a digital twin of a six-axis robot arm with ROS, Python and Three.js so students could crash it virtually first. And [Pawel Zajaczkowski](https://www.conf42.com/Python_2024_Pawel_Zajaczkowski_s_bb_x_y_z_a_generations_tech) of Xebia talked about generations in tech teams, with a line worth keeping: "Don't use it as a hammer labeled millennial or boomer and just use it on everyone," Pawel Zajaczkowski said at Conf42 Python 2024.

## Thanks to the partners

[StarterAI](https://www.starterai.dev/) joined as newsletter partner, with media partners including [Manning](https://www.manning.com), [Packt](https://www.packtpub.com/), [Infosec Conferences](https://infosec-conferences.com), [80 Level](https://80.lv) and [No Fluff Jobs](https://nofluffjobs.com/?utm_source=partner_website&utm_medium=logo&utm_campaign=patronage&utm_term=&utm_content=conf42).

Every talk is on the [Conf42 Python 2024 page](https://www.conf42.com/python2024) and in the [YouTube playlist](https://www.youtube.com/playlist?list=PLIuxSyKxlQrDgQLm-W_f3TJi5UuR2KXfc). The series returned a year later as [Conf42 Python 2025](https://www.conf42.com/python2025).
