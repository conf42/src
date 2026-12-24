# When the chatbot reads your glucose monitor - AI-driven IoT in healthcare

Conf42 Blog, 2026-12-08. https://www.conf42.com/blog/iot2024/iot-chatbots-healthcare-scale

In short: Abhishek Vajpayee (Metropolis Technologies) and Rathish Mohan at Conf42 Internet of Things (IoT) 2024 on IoT-fed healthcare chatbots and scaling them

A healthcare chatbot that only reads what you type knows less than your smartwatch. At Conf42 Internet of Things (IoT) 2024, Abhishek Vajpayee (Metropolis Technologies) and Rathish Mohan (Lore | Contagious Health) explained how IoT-based chatbots take sensor and device data as input, why that makes round-the-clock, personalised care possible, and what infrastructure it takes to keep those systems fast as the patient base grows.

It is a two-speaker overview that moves from chatbot architecture to recommender systems to ML infrastructure best practice. Expect a map of the territory rather than a system they built.

## How is an IoT chatbot different from a regular one?

Mohan starts with the classic architecture. A user sends input (text, voice, an image, a button click) through some interface; a processing module, anything from a rule-based engine to a stack of ML submodules, works out a response; back-end services call knowledge bases and other models to build the final answer.

An IoT chatbot keeps that shape but adds a new input layer: signals from sensors, smart devices and IoT gateways, pushed to the cloud and handed to an NLP engine, a voice engine or a full dialogue manager. The result is a bot whose answers are context-aware because they draw on what the devices report, not just on what the patient remembers to say.

## Accessibility first, then personalisation

The first payoff is availability. Device-driven systems work around the clock, past office hours and geography, and voice-enabled devices make care easier to reach for elderly and disabled patients: a voice assistant can remind someone to take medication or talk them through managing a chronic condition. The detection side can be automated so events trigger the right care.

Personalisation comes from recommendation algorithms. Mohan walks through collaborative filtering (learning from behaviour), content-based filtering (matching item attributes to preferences) and hybrid or ensemble models that combine both. His example is a wearable tracking sleep patterns that recommends lifestyle changes or signals a physician when it spots irregularities.

## Personalisation at scale is an infrastructure problem

"Personalization at scale introduces challenges," Abhishek Vajpayee said at Conf42 Internet of Things (IoT) 2024. As users and data grow, the system still has to answer with low latency. He points to Netflix, which processes billions of recommendations a day, as proof the pattern works at scale and can carry over to analysing patient data.

The building blocks he names are the familiar ones: cloud platforms such as AWS, Google Cloud and Azure, with managed ML services like SageMaker, Vertex AI and Azure ML; containers and Kubernetes; streaming ingestion with Apache Kafka or Google Pub/Sub; Hadoop and Spark for distributed processing; and serverless compute for bursty load.

His best practices are short and sensible:

- store structured and unstructured data in a data lake, on distributed storage such as HDFS or Amazon S3
- tune hyperparameters at scale and train across GPUs or TPUs
- automate model deployment and testing with CI/CD
- monitor model performance with tools like Prometheus and Grafana

He also frames shared infrastructure as a team accelerator: pre-built platforms shorten time to value and let teams scale without overhauls.

## Real-world cases and the open problems

Two examples anchor the talk: AI chatbots that handled millions of COVID-19 queries during the pandemic and took load off health systems, and IoT glucose monitors that send real-time alerts to doctors and patients to prevent diabetic emergencies.

The closing is candid about what still needs work: data privacy (HIPAA compliance for sensitive health information), integration between many devices and healthcare systems, and reliability for functions where downtime is not an option.

## Who should watch

Engineers and product owners starting on health-tech chatbots or remote monitoring who want the architecture and the infrastructure checklist in one place. Teams already running ML in production will recognise most of the stack.

## Related Conf42 talks

- The same duo on [healthcare chatbot transparency with explainable AI](https://www.conf42.com/DevSecOps_2024_Abhishek_Vajpayee_Rathish_Mohan_healthcare_chatbot_transparency) at Conf42 DevSecOps 2024.
- Nick Rezaee (Harvard University) on [AI agents that act on health data](https://www.conf42.com/AI_Agents_2026_Nick_Rezaee_health_wearables_intervene) at Conf42 AI Agents 2026.
- Ramakrishna Ambati (Visby Medical) on [predictive maintenance for medical diagnostic systems](https://www.conf42.com/Internet_of_Things_IoT_2025_Ramakrishna_Ambati_maintenance_predictive_medical) at Conf42 Internet of Things (IoT) 2025.

[Watch Abhishek Vajpayee and Rathish Mohan's talk](https://www.conf42.com/Internet_of_Things_IoT_2024_Abhishek_Vajpayee_Rathish_Mohan_ai_healthcare)

[Watch the talk on YouTube](https://youtu.be/j3FdrrV1uyM).

## Watch the talk

[Empowering Healthcare with AI-Driven IoT: Enhancing Accessibility, Personalization, and Data Integrity](https://www.conf42.com/Internet_of_Things_IoT_2024_Abhishek_Vajpayee_Rathish_Mohan_ai_healthcare) at Conf42 Internet of Things (IoT) 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
