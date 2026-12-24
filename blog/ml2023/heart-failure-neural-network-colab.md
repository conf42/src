# A heart failure classifier in a Colab notebook, step by step

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/ml2023/heart-failure-neural-network-colab

In short: Yogesh Seenichamy (State Farm) at Conf42 Machine Learning 2023 on building a Keras neural network that predicts heart disease from patient records

Heart disease causes one in five deaths in the United States, and the traditional ways of spotting heart failure early, clinical assessment, imaging and biomarkers, are slow, costly or not specific enough. At Conf42 Machine Learning 2023, Yogesh Seenichamy (State Farm) built a small neural network in Google Colab that predicts heart disease from routine patient data and reached about 79% accuracy in a handful of lines.

It is a beginner's walkthrough, and an honest one: he says plainly which choices were arbitrary and where a real project would go further.

## What problem is the model for?

His numbers frame the stakes: one in five US deaths caused by heart disease, roughly 655,000 a year, and an average cost of $30,000 to treat heart failure. Clinical assessment relies on a doctor's reading of symptoms, history and an exam, which can lead to inconsistent diagnoses; imaging such as CT and MRI is expensive; biomarkers are not specific enough. Delays in diagnosis lead to worse outcomes. Machine learning, he argues, can spot patterns across many records that a single assessment misses, and published work already finds ML more accurate than traditional models for this.

## What data does it use?

The dataset is the Kaggle heart failure prediction set, which combines records from several hospitals in the UCI Machine Learning Repository into one larger table, giving him more rows than any single source. Each row is a patient: numeric fields such as age, resting blood pressure, cholesterol and maximum heart rate, categorical ones such as sex, chest pain type, resting ECG result and ST slope, and a heart disease label of 0 or 1.

## How is the network built?

Preprocessing is the classic sequence. Neural networks want numbers, so categorical columns get one-hot encoded: the chest pain column becomes one column per type, with a 1 in the matching one. Inputs are everything but the label. Scikit-learn's `train_test_split` holds out 20% for testing (around 800 training rows and 200 test rows by his estimate), and a `StandardScaler` keeps the inputs small.

The model is a Keras `Sequential`: an input layer sized to the features, two hidden layers of 16 neurons with ReLU, and one sigmoid output neuron that reads as the probability of heart disease. He compiles with the Adam optimiser and an accuracy metric, then trains for 100 epochs with a 33% validation split. Predictions above 0.5 count as heart disease.

Yogesh Seenichamy said at Conf42 Machine Learning 2023 that "we got an accuracy of around 79%, which isn't too bad considering how few lines of code this really is." He is upfront that the architecture was not tuned: "to be honest, a lot of the choices are arbitrary." Trying different layer sizes and settings is the obvious next step.

## From notebook to something people can use

The last step is deployment: host the trained model behind a simple web form where someone enters their age, blood pressure and the other fields and gets a prediction back. He built one while comparing models. The Colab notebook is linked from his slides.

## Who should watch

Students and developers who want to see a complete, small supervised learning project on medical data from CSV to prediction. Practitioners will know every step; the value here is the clarity. Keep in mind it is a learning exercise on a public dataset, not a validated clinical tool.

## Related Conf42 talks

- Milecia McGregor on [convolutional neural networks](https://www.conf42.com/Machine_Learning_2021_Milecia_McGregor_Convolutional_Neural_Networks).
- Aishwarya Pai on [scaling MLOps in healthcare](https://www.conf42.com/MLOps_2025_Aishwarya_Pai_mlops_healthcare_scaling).
- Kamal Gupta on [machine learning for healthcare](https://www.conf42.com/Golang_2025_Kamal_Gupta_healthcare_ml).

[Watch Yogesh Seenichamy's talk](https://www.conf42.com/Machine_Learning_2023_Yogesh_Seenichamy_ml_healthcare)

[Watch the talk on YouTube](https://youtu.be/rcBZIm7YdHk).

## Watch the talk

[Utilizing The Power of Machine Learning in Healthcare](https://www.conf42.com/Machine_Learning_2023_Yogesh_Seenichamy_ml_healthcare) at Conf42 Machine Learning 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
