# Conf42 Machine Learning 2021 - the model is the easy part

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/conf42-machine-learning-2021-roundup

In short: Conf42 Machine Learning 2021 roundup - the first ML edition, on MLOps pipelines, monitoring model output, responsible AI, deep learning in practice and inference speed

Conf42 Machine Learning 2021 was the first ML edition of Conf42, held online on July 29, 2021, with 23 talks. Most of them agreed on one uncomfortable thing: training a model is the small box in the middle of the diagram. Getting data in, getting predictions out, keeping them trustworthy and fast, and deciding whether the problem needed ML at all took up the rest of the day.

All the talks are on the [Conf42 Machine Learning 2021 event page](https://www.conf42.com/ml2021) and in the [YouTube playlist](https://youtube.com/playlist?list=PLIuxSyKxlQrD02X7IKNNxFMy_K8oEejAu).

## Why do ML projects fail?

[Karl Weinmeister](https://www.conf42.com/Machine_Learning_2021_Karl_Weinmeister_10_Things_That_Go_Wrong_with_ML_Projects) of Google listed ten things that go wrong, grouped into building the model, accuracy, transparency and fairness, and MLOps - starting with whether the problem is a good fit for machine learning in the first place. [Marianna Diachuk](https://www.conf42.com/Machine_Learning_2021_Marianna_Diachuk_Deploying_machine_learning_models) of Restream brought the war stories: her first model's scaling trouble, more than 20 models behind one prediction service, and why deployment is about preserving the model, with tests and code quality to match.

## MLOps: from notebook to pipeline

[Antje Barth](https://www.conf42.com/Machine_Learning_2021_Antje_Barth_Automate_workflows_pipelines) of AWS opened the day on automating workflows with pipelines, arguing that people and process matter at least as much as the tooling. [Mofizur Rahman](https://www.conf42.com/Machine_Learning_2021_Mofizur_Rahman_E2E_ML_Platform_Kubernetes) of IBM stood up an end-to-end platform on Kubernetes with Kubeflow, and [Joshua Arvin Lat](https://www.conf42.com/Machine_Learning_2021_Joshua_Arvin_Lat_Pragmatic_Machine_Learning_and_ML_Engineering_Amazon_SageMake) of NuWorks Interactive Labs, author of the Machine Learning with Amazon SageMaker Cookbook, made the pragmatic case for using a platform's built-in features before writing your own. [Suraj Muraleedharan](https://www.conf42.com/Machine_Learning_2021_Suraj_Muraleedharan_ML_environment_regulatory_customers) of AWS covered the harder version for banks, insurers and healthcare, where the ML environment has to satisfy a regulator. [Nicola Pietroluongo](https://www.conf42.com/Machine_Learning_2021_Nicola_Pietroluongo_Serverless_Deep_Learning) of AWS served a deep learning model as a Lambda container behind API Gateway, and [Tim Spann](https://www.conf42.com/Machine_Learning_2021_Tim_Spann_From_Stream_to_Lake) of StreamNative streamed data into a lake with open source tools.

## Who watches the model's output?

[Hila Fox](https://www.conf42.com/Machine_Learning_2021_Hila_Fox_Monitoring_AI_Pipelines_Output_As_Product) of Augury gave the most quotable numbers: over 50 million hours of monitoring across 80,000 machines, dozens of algorithms, and 99.87% of detections filtered out by a detection-management layer before a customer sees them. Her point was to monitor AI output the way you monitor a product. [Tempest van Schaik](https://www.conf42.com/Machine_Learning_2021_Tempest_van_Schaik_Responsible_AI_in_Health) of Microsoft took responsible AI from principles to practice in health, borrowing from the ethics of biomedical research and describing her team's responsible AI review board.

## Deep learning, with code

[Milecia McGregor](https://www.conf42.com/Machine_Learning_2021_Milecia_McGregor_Convolutional_Neural_Networks) of Iterative built a CNN in Python and tracked a training experiment with DVC. [Eduardo Dixo](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study) of Continental compared Faster R-CNN and RetinaNet with the DETR transformer on drone footage; on their dataset DETR handled large cars but trailed the CNNs badly on small and medium ones. [Pawel Skrzypek and Anna Warno](https://www.conf42.com/Machine_Learning_2021_Pawel_Skrzypek_Anna_Warno_Time_Series_Forecasting_Methods) of 7bulls.com reviewed time series forecasting since the 2018 M4 competition results, with GluonTS for the hands-on part. [Nidal Albeiruti](https://www.conf42.com/Machine_Learning_2021_Nidal_Albeiruti_Feature_Engineering_Techniques_Binary_IoT_Sensors) of AWS squeezed features out of binary IoT sensors with SageMaker Data Wrangler.

## Language, text and search

[Gajendra Deshpande](https://www.conf42.com/Machine_Learning_2021_Gajendra_Deshpande_Multilingual_Natural_Language_Processing) of KLS Gogte Institute of Technology toured Python libraries for multilingual NLP - googletrans, Stanza, iNLTK - and where they still fall short. [Dinesh Subramani](https://www.conf42.com/Machine_Learning_2021_Dinesh_Subramani_Natural_language_modelling_Amazon_SageMaker_BlazingText_algor) of AWS trained word embeddings for Tamil with SageMaker BlazingText. [Matteo Gabrielli](https://www.conf42.com/Machine_Learning_2021_Matteo_Gabrielli_Empower_business_insights_text) of AWS pulled insights out of paper documents with Textract, and [Laura Ham](https://www.conf42.com/Machine_Learning_2021_Laura_Ham_Weaviate_outofthebox_machine_learning_models) of SeMI Technologies demoed Weaviate, a vector search engine that mixes semantic and scalar search.

## Getting it into production, fast

[Aditya Lohia](https://www.conf42.com/Machine_Learning_2021_Aditya_Lohia_Deploying_ML_solutions_low_latency) of Tod'Aers attacked inference latency in Python with NVIDIA TensorRT and DeepStream. [Ron Lyle Dagdag](https://www.conf42.com/Machine_Learning_2021_Ron_Lyle_Dagdag_Leverage_Power_ONNX) of Spacee pitched ONNX as the PDF of models: train anywhere, run anywhere. [Asif Mujawar](https://www.conf42.com/Machine_Learning_2021_Asif_Mujawar_Seamless_Customer_Service_Amazon_Connect_Alexa) of AWS wired Alexa and Amazon Connect into a contact centre, and [Madalina Burci](https://www.conf42.com/Machine_Learning_2021_Madalina_Burci_Security_at_your_fingertips) of TypingDNA showed typing biometrics as a second factor. The most charming application came from [Nicolas Metallo](https://www.conf42.com/Machine_Learning_2021_Nicolas_Metallo_History_meets_AI_ancient_coins) of AWS, who helped the University of Oxford and the Ashmolean Museum catalogue Roman provincial coins with ML.

## Sponsors

Thanks to gold sponsor [Amazon Web Services](https://aws.amazon.com/), which also fielded a large share of the speakers, and silver sponsors [Chaos Native](https://www.chaosnative.com/), [Microsoft](https://www.microsoft.com/en-ie/), [Restream](https://restre.am/59bA), [SeMI Technologies](https://www.semi.technology/products/weaviate/index.html), [StreamNative](https://streamnative.io/en/cloud/hosted) and [TypingDNA](https://www.typingdna.com/).

The series came back as [Conf42 Machine Learning 2022](https://www.conf42.com/ml2022) and has run every year since, with ever larger models in the small box in the middle.
