# Retail AI is a data problem wearing a chatbot costume

Conf42 Blog, 2026-11-30. https://www.conf42.com/blog/ml2025/retail-ai-stack-data-before-models

In short: Hari Prasad Bomma of Risamsoft maps retail AI at Conf42 Machine Learning 2025, from inventory forecasting to the six kinds of data that feed it.

A chatbot answering a question about stock is also recording a demand signal. At Conf42 Machine Learning 2025, Hari Prasad Bomma, Senior Data Engineer at Risamsoft with 18 years in the field, presents AI in retail as one connected system: the assistant collects intent, intent feeds forecasting, forecasting drives restocking. His point is that the value comes from wiring the pieces together, and that the wiring is made of data.

It's an overview talk based on his published article of the same name, and it covers a lot of ground: trends, applications, technologies, frameworks, data types and a case study.

## Three trends, one expectation

Bomma frames the market with a projection of AI in retail growing from 26.9 billion dollars in 2023 to over 60 billion by 2030, then names three trends. Hyper-personalisation uses purchase history, location and other touchpoints to tailor the experience. Real-time dynamic pricing, long used by airlines and hotels, arrives in stores; a grocery shop can move prices with expiry dates or foot traffic. And physical stores catch up with e-commerce through footfall analytics, automated checkout and computer vision that tracks shelf interactions.

The applications are the familiar list done in order: inventory management that predicts buying trends weeks ahead, time-series demand forecasting (stock raincoats before the wet season), recommendations, NLP assistants that handle FAQs and returns around the clock, fraud detection and sentiment analysis of reviews.

## Pick the framework by the problem

The technology section pairs core capabilities with the data they need: NLP with text and speech, computer vision with images and video, predictive analytics with structured sales and transactions, recommendation engines with behaviour. Then the frameworks. TensorFlow for forecasting and shelf-image stock detection. PyTorch for chatbots, dynamic pricing and sentiment. Azure AI for managed deployment with anomaly detection and product tagging. Amazon SageMaker for personalisation, supply chain and search ranking.

His rule of thumb: optimising logistics points at TensorFlow or SageMaker, building a conversational assistant points at PyTorch. You don't need to reinvent the wheel.

## Six kinds of data, one quality bar

The most useful slide breaks retail data into six types: time series (sales, foot traffic, seasonality, for LSTM or ARIMA forecasting), transactions (SKUs, payments, discounts, store and customer IDs), text (reviews and social posts), visual (camera feeds for theft detection and product categorisation), audio (voice commerce), and clickstream (every click, scroll and exit). Without clean, well-labelled and regularly refreshed data, he says, even the strongest tools aren't much use.

## The case study

Bomma's own analysis used an open retail dataset with sales history, customer demographics and transactions. He segmented customers for targeted campaigns, used regression to find seasonal and regional patterns that informed product placement and ad timing, applied predictive models to stores that kept overstocking low-demand items, ran sentiment analysis on reviews to prioritise quality control, and evaluated promotions with uplift modelling. It's a sensible template for a first retail ML project with open tools and Python.

## Who should watch

Data engineers moving into retail and retail teams scoping their first ML projects. It's a survey: experienced retail data scientists will recognise every slide, but the data-type breakdown is a good checklist to hand to a new hire.

## Related Conf42 talks

- Sanjay Basu of TCS on [LLM-driven cognitive commerce for grocery retail in Go](https://www.conf42.com/Golang_2026_Sanjay_Basu_building_cognitive_commerce).
- Priyank Jain on [a KPI-agnostic anomaly detection pipeline for retail operations](https://www.conf42.com/MLOps_2026_Priyank_Jain_anomaly_detection_retail).
- Sijo Valayakkad Manikandan of Nike on [retail forecasting with advanced AI models](https://www.conf42.com/Prompt_Engineering_2024_Sijo_Valayakkad_Manikandan_retail_forecasting_ai).

[Watch Hari Prasad Bomma's talk](https://www.conf42.com/Machine_Learning_2025_Hari_Prasad_Bomma_retail_intelligence_assistance)

[Watch the talk on YouTube](https://youtu.be/ipXPVaVPrL4).

## Watch the talk

[Artificial Intelligence for Store Assistance: Exploring the Integration of AI and ML in Retail Environments](https://www.conf42.com/Machine_Learning_2025_Hari_Prasad_Bomma_retail_intelligence_assistance) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
