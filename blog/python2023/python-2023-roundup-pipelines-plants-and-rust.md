# Conf42 Python 2023: the ML pipeline is a myth, the houseplants are real

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/python-2023-roundup-pipelines-plants-and-rust

In short: Conf42 Python 2023 roundup: feature/training/inference pipelines, time series, Kafka and Pulsar streams, PyO3, benchmarks in CI and careers

Conf42 Python 2023 ran online on March 9, 2023, with 19 talks. The language was the only thing they had in common, which is the point of a Python conference: one talk refactored production machine learning, another monitored a houseplant with a Raspberry Pi, a third moved the hot loop into Rust. The thread running under most of them was data in motion, from sensors and Kafka topics to wastewater and vocabulary words, and the plumbing it takes to get Python code that handles it into production and keep it fast once there.

Every talk is on the [Conf42 Python 2023 event page](https://www.conf42.com/python2023) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrAQvOGI7luETNU9nsDlXeT1).

## Is the end-to-end ML pipeline a myth?

[Jim Dowling](https://www.conf42.com/Python_2023_Jim_Dowling_pipeline_myth_production_ml_systems_feature_training_inference_pipelines), CEO of Hopsworks, went after the diagram from every MLOps course: data in, validated, featurised, trained, evaluated, served, all in one pipeline. "In practice, I've never seen an end to end pipeline written like this," Jim Dowling said at Conf42 Python 2023. His replacement is three pipelines with clear contracts between them: a feature pipeline that turns raw data into features, a training pipeline that turns features into models, and an inference pipeline that turns models and new features into predictions. Smaller pieces, each one testable and each one owned.

The applied ML talks showed what those pipelines feed. [Alex Smolyak](https://www.conf42.com/Python_2023_Alex_Smolyak_data_science_machine_learning_wastewater_intelligence), data director at Kando, described machine learning on wastewater sensor data that classifies pollution events in real time and points treatment facilities to the most likely source. [Michael Wehar](https://www.conf42.com/Python_2023_Michael_Wehar_build_applications_language_learning) of Swarthmore College showed Word of the Hour, which posts a vocabulary word every hour with translations, crowdsourced for 40 languages, to about 30 social media pages. [Justin Patriquin](https://www.conf42.com/Python_2023_Justin_Patriquin_sensitive_data_machine_learning_models) of Cape Privacy covered protecting sensitive data and models with confidential computing on AWS Nitro Enclaves, driven from the PyCape SDK, and [Jose Manuel Ortega](https://www.conf42.com/Python_2023_Jose_Manuel_Ortega_tips_tricks_data_science_projects) gathered tips for data science projects across the ML lifecycle, scikit-learn included.

## Why did two talks monitor houseplants?

Because plants make honest streaming demos. [Danica Fine](https://www.conf42.com/Python_2023_Danica_Fine_practical_pipelines_alerting_system_ksqldb), senior developer advocate at Confluent, built a soil-moisture alerting system with Apache Kafka, ksqlDB and a Raspberry Pi that ends in a message on her phone, and used it to teach thinking in events. [Anais Dotis-Georgiou](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_iot_monitoring_app_influxdb_flask_edge_cloud_replication) of InfluxData built a plant monitor of her own with four sensors, Flask, Telegraf and InfluxDB with edge-to-cloud replication, and in [a second talk](https://www.conf42.com/Python_2023_Anais_DotisGeorgiou_time_series_database_application_architecture) explained when a time series database belongs in your architecture at all.

[Tim Spann and David Kjerrumgaard](https://www.conf42.com/Python_2023_Tim_Spann_David_Kjerrumgaard_ml_enhanced_event_streaming_apps_microservices) of StreamNative covered the same ground with Apache Pulsar and Python microservices, including Pulsar's native support for several messaging protocols, Kafka's among them. [Peter Vidos](https://www.conf42.com/Python_2023_Peter_Vidos_reports_streamlit_ipyvizzu), CEO of Vizzu, turned the resulting data into animated, explorable reports in Streamlit with ipyvizzu, and [Mario Garcia](https://www.conf42.com/Python_2023_Mario_Garcia_generate_test_data_database_project) of Percona generated test data for databases with Faker, pandas and a multiprocessing pool across every CPU core.

## How do you keep Python fast and connected?

[Everett Pompeii](https://www.conf42.com/Python_2023_Everett_Pompeii_catch_performance_regressions), founder of Bencher, started from a feature that set production on fire three weeks after launch and argued performance regressions should be caught in CI instead: pytest-benchmark for the measurements, continuous benchmarking with Bencher to block the regression. [Moshe Zadka](https://www.conf42.com/Python_2023_Moshe_Zadka_pyo3_rust) of Twisted showed PyO3 and maturin: prototype in Python, then move the hot path to Rust, which turns out to be surprisingly easy. [Aditya Mattos](https://www.conf42.com/Python_2023_Aditya_Mattos_grpc_fast_scalable_apis) of Kandji built a gRPC server and client in Python, with gRPC-Web for front ends. [Hila Israeli](https://www.conf42.com/Python_2023_Hila_Israeli_one_platform_product_revolution_customers_developers_sales) of OwnBackup told how one global platform service fixed user management across regions that each had their own server and database.

## What about security and operations?

[Wiktoria Dalach](https://www.conf42.com/Python_2023_Wiktoria_Dalach_great_security_one_question_away), who moved from engineering to her company's security team, reduced security to the CIA triad and one question: how can the confidentiality, integrity and availability of your project be broken? [Doug Sillars](https://www.conf42.com/Python_2023_Doug_Sillars_automate_cloudops_operations) of unSkript cited a study that support and operations take up to 55% of developer time, and showed runbooks as Python in Jupyter notebooks to win some of it back.

## Careers, written and consulted

Two talks were about the people writing the Python. [Lauren Hayward Schaefer](https://www.conf42.com/Python_2023_Lauren_Hayward_Schaefer_level_up_technical_career_writing) of Grammarly told how answering forum questions, eventually as a top 1% user, moved her career, and gave five ways to write better. [Matt Harrison](https://www.conf42.com/Python_2023_Matt_Harrison_consulting_introverted_developers) of MetaSnake gave consulting advice for introverts: let conferences and books bring the work in, and get an accountant first.

## Sponsors

Thanks to gold sponsors [Cape Privacy](https://capeprivacy.com/) and [InfluxData](https://www.influxdata.com/), who both had speakers on the programme, and to media partners [Manning Publications](https://www.manning.com), [Packt](https://www.packtpub.com/), [bpb online](https://bpbonline.com/), [IT Schulungen](https://www.it-schulungen.com/), [Infosec Conferences](https://infosec-conferences.com), [Forte Group](https://fortegrp.com/), [80 Level](https://80.lv), [Dev It Jobs](https://devitjobs.uk/), [No Fluff Jobs](https://nofluffjobs.com/) and [SOLID jobs](https://solid.jobs/offers/it).

The series continued with [Conf42 Python 2024](https://www.conf42.com/python2024). The plants, we assume, are still alerting.
