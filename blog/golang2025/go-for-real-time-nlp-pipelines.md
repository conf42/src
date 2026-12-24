# Go for real-time NLP pipelines, and where Python still wins

Conf42 Blog, 2026-12-02. https://www.conf42.com/blog/golang2025/go-for-real-time-nlp-pipelines

In short: Sunil Kumar Mudusu of Church Mutual Insurance Company at Conf42 Golang 2025 on Go for real-time NLP with goroutines, Kafka and TensorFlow's Go API.

Python owns NLP research, but a chatbot or spam filter in production lives or dies on latency and throughput. At Conf42 Golang 2025, Sunil Kumar Mudusu, Lead AI Engineer and Data Engineer at Church Mutual Insurance Company, argued that Go is a strong choice for the real-time part of the text pipeline: goroutines for parallel processing, Kafka for streaming input, and the TensorFlow Go API to serve pre-trained models.

The session is listed as a talk about data transformation in AI workflows; the recording itself focuses on real-time NLP. It is short, about six minutes, and works as a survey.

## Why real-time NLP is a systems problem

Sunil opens with the three pressures on real-time NLP: latency, scalability and efficiency. Go's answers are its compiled speed, built-in concurrency, ability to scale and small memory footprint. None of these make a model smarter; they make the plumbing around the model cheaper and faster.

## The Go NLP toolbox is small but real

He names the libraries to know: spaGO, prose for classic NLP tasks, the TensorFlow Go API for running trained models, and Kafka clients for streaming. The use cases he lists are the familiar ones: chatbots and assistants, sentiment analysis, real-time stream processing with Kafka, spam filtering and content moderation, and speech-to-text pipelines.

## Goroutines plus Kafka is the pattern

The architecture idea is simple. Kafka delivers text messages as a stream; Go consumers fan them out to goroutines connected by channels so many documents get tokenised, classified or scored in parallel; the low memory use lets the service keep up with high throughput without falling over. Pre-trained models are loaded through the TensorFlow Go API and run inside that same pipeline, so the Go service does not need to call out to a separate Python server for every message.

## An honest comparison with Python

The comparison slide is the best part because it does not oversell. Go is faster, handles concurrency better, uses less memory and scales more easily. Python has many more NLP libraries, and Go has fewer options. Sunil's conclusion is that Go's ecosystem for NLP is still maturing, and the limitation will only go away with more library development and community growth.

In practice that suggests a split many teams already use: research and training in Python, high-volume inference and preprocessing in Go.

## Who should watch

Go developers who have been asked to put text classification or sentiment analysis behind a streaming system, and data engineers weighing Go for preprocessing. It is a quick overview with a code slide on goroutines for parallel NLP rather than a full tutorial, so plan to read the library docs afterwards.

## Related Conf42 talks

- [Mohit Mittal on NLP for cloud-native applications](https://www.conf42.com/Cloud_Native_2025_Mohit_Mittal_nlp_text_processing_analytics), text analytics at scale.
- [Vishal Khadake on NLP for incident management](https://www.conf42.com/Incident_Management_2024_Vishal_Khadake_49_nlp_sentiment_language), using sentiment analysis on tickets.
- [Ujjwala Modepalli on client-side NLP in JavaScript](https://www.conf42.com/JavaScript_2025_Ujjwala_Modepalli_client_side_nlp), the opposite end of the latency trade-off.

[Watch Sunil Kumar Mudusu's talk](https://www.conf42.com/Golang_2025_Sunil_Kumar_Mudusu_ai_transformation_workflows)

[Watch the talk on YouTube](https://youtu.be/6epPhwd1PH8).

## Watch the talk

[Optimizing Data Transformation with Golang in AI Workflows](https://www.conf42.com/Golang_2025_Sunil_Kumar_Mudusu_ai_transformation_workflows) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
