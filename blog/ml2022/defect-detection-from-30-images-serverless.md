# Catching factory defects with 30 images and a serverless pipeline

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/defect-detection-from-30-images-serverless

In short: Mohsin Khan (AWS) at Conf42 Machine Learning 2022 on product defect detection with Amazon Lookout for Vision and serverless AWS services

A scratched circuit board costs a manufacturer far more once it ships than while it is still on the line. Mohsin Khan, Solutions Architect at AWS, shows at Conf42 Machine Learning 2022 how to catch defects with Amazon Lookout for Vision, which builds a custom anomaly model from as few as 30 images, and how to wrap it in a fully serverless pipeline that stores results, emails quality managers and feeds dashboards.

It is an AWS talk about AWS services, and it says so. Lookout for Vision itself has since been retired by AWS, but the event-driven architecture around it (S3, Step Functions, DynamoDB, Firehose, SNS, CloudWatch) is the part you can reuse with any vision model.

## Why does quality cost so much?

Mohsin opens with the money. Citing Aberdeen Strategy & Research, many organisations carry true quality-related costs of 15% to 20% of sales revenue, and some go as high as 40%. U.S. manufacturers paid an estimated $26 billion in warranty claims in 2018. The metrics behind those costs are defect rework, scrap, customer returns, warranty complaints and corrective action processes.

The two existing answers both have a weakness. Manual inspection, inline or end-of-line, is agile and flexible but limits throughput, is subjective, and has a feedback loop of days, hours or minutes. Classic machine vision is fast and repeatable but needs high upfront spend and purpose-built hardware, and does not adapt.

## Lookout for Vision in four steps

The pitch is a managed service with no ML expertise required: create a model from as few as 30 images, train in the cloud, use lower-resolution cameras, and let process engineers and operators send feedback in real time to improve the model. Its use cases range from surface defects (a scratch) and shape defects (bad solder) to the absence or misalignment of parts in a blister pack and consistency problems in a steel coil.

The demo walks through printed circuit boards with scratches, bent pins and improper soldering:

- Create an S3 bucket and a project, then a dataset from two S3 folders named normal and anomaly; Lookout for Vision infers labels from the folder names.
- Click train, then read precision, recall and F1 score in the console.
- Run a trial detection on new images, mark each prediction correct or incorrect, and fold that feedback into the next model version.
- Start the model from the CLI and call DetectAnomalies on an image to get a binary normal/anomalous result with a confidence score.

That binary result drives what the quality manager does next: classify, grade, bin and ship, rework, scrap, investigate the process, or improve the model.

## What the serverless architecture looks like

The more interesting half is the solution architecture, built around four personas: the camera or client app, data science admins, business users and quality managers.

1. The camera calls API Gateway (optionally through a custom Lambda authorizer) to get a signed S3 URL, then uploads the image with metadata such as camera ID, assembly line ID and image ID.
2. The S3 upload event starts an AWS Step Functions workflow with three Lambda steps: call DetectAnomalies, write the result to DynamoDB, publish to an SNS topic that emails operators (or texts them, or hits your own HTTP endpoint).
3. A DynamoDB stream feeds a Lambda that enriches each record and hands it to Kinesis Data Firehose, which batches records into an S3 data lake for Amazon QuickSight.
4. CloudWatch collects logs, dashboards and alarms, for example when defects exceed a threshold.

A small static front end behind CloudFront and Cognito lets admins start and stop the model without the console. Apart from the QuickSight visuals, the whole thing deploys from one CloudFormation template, published on GitHub as the amazon-lookout-for-vision-serverless-app sample.

## The demo, end to end

The second demo uses a metal casting dataset of more than 6,000 images. A Python script plays the camera, uploading images with metadata; emails arrive with the image ID, its S3 location, the timestamp and the confidence score, while the CloudWatch dashboard counts processed images and detected anomalies. QuickSight shows records by assembly line, results over time and the confidence distribution.

Then comes the step every cloud bill wants you to remember:

"Once we've done with the inferencing, we can stop the model so that we don't incur any sort of additional cost," Mohsin Khan said at Conf42 Machine Learning 2022.

He closes with edge inference for low-latency lines or patchy connectivity, with a reference architecture built on AWS IoT Greengrass and IoT SiteWise.

## Who should watch

Engineers building inspection or anomaly pipelines in manufacturing, and anyone who wants a clean reference for an event-driven ML inference flow on AWS. If you need to train vision models yourself, look elsewhere; this is about wiring a managed model into production.

## Related Conf42 talks

- Nicola Pietroluongo on [serverless deep learning](https://www.conf42.com/Machine_Learning_2021_Nicola_Pietroluongo_Serverless_Deep_Learning) at Conf42 Machine Learning 2021.
- Eduardo Dixo on [object detection with transformers and CNNs in a drone case study](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study) at Conf42 Machine Learning 2021.
- Argo Saakyan on [cascade models for computer vision](https://www.conf42.com/Machine_Learning_2023_Argo_Saakyan_cascade_models_computer_vision_accuracy_performance) at Conf42 Machine Learning 2023.

[Watch Mohsin Khan's talk](https://www.conf42.com/Machine_Learning_2022_Mohsin_Khan_product_defect_detection_computer_vision)

[Watch the talk on YouTube](https://youtu.be/DGajwPBwyC4).

## Watch the talk

[Serverless Architecture for Product Defect Detection Using Computer Vision](https://www.conf42.com/Machine_Learning_2022_Mohsin_Khan_product_defect_detection_computer_vision) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
