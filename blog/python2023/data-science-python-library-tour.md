# The scikit-learn features data scientists forget, plus a deep learning map

Conf42 Blog, 2026-12-19. https://www.conf42.com/blog/python2023/data-science-python-library-tour

In short: Jose Manuel Ortega at Conf42 Python 2023 on the machine learning lifecycle and the Python libraries for each stage, from pandas profiling to PCA and Keras

Python won machine learning on readability and libraries, but the libraries are the part people only half know. At Conf42 Python 2023, Jose Manuel Ortega, a Python developer and security researcher from Spain and author of a Spanish-language book on big data, machine learning and data science with Python, walks through the stages of a data science project and the Python tool that fits each one, with the most time spent on the scikit-learn features that even experienced practitioners skip.

It is an introductory survey, a good map for someone starting out or filling gaps, not an in-depth study of any single library.

## Which library for which job?

Ortega opens with the case for Python: simple, readable, general purpose, and fast to prototype in, with use cases from spam filters and recommendation systems to personal assistants and fraud detection. His map of the ecosystem: Keras, TensorFlow and scikit-learn for machine learning; NumPy and SciPy for scientific computing; OpenCV for computer vision; NumPy and pandas for data analysis; NLTK and spaCy for natural language processing.

NumPy's n-dimensional array comes first. Jose Manuel Ortega said at Conf42 Python 2023: "The main advantage of Numpy is its speed, mainly to the fact that it is developed in C programming language". pandas builds on it, and its DataFrame, a size-mutable two-dimensional table, handles reading formats, selecting subsets, filling missing data, grouping and joining. A tip worth stealing: pandas profiling produces an exploratory data analysis report as interactive HTML in a few lines, `ProfileReport(data)` and `to_file('output.html')`.

## The lifecycle, in five steps

He describes the machine learning lifecycle as a cyclical process: define the objectives, acquire and clean the data, build the model by picking an algorithm and a target variable, interpret and communicate the results, and implement, document and maintain the project. On interpretation he makes a practical point: the more interpretable the model, the easier it is to meet regulatory requirements and explain its value to management.

## scikit-learn's hidden gems

The meat of the talk is scikit-learn beyond `fit` and `predict`. Experienced practitioners, he warns, rarely know all of what the package can do, and he lists six features:

- **Pipelines**: `make_pipeline` chains estimators (his example is `Binarizer()` then `MultinomialNB()`), so feature selection, normalisation and classification run as one fixed sequence and are easier to track.
- **Grid search**: `get_params()` shows an estimator's hyperparameters; a search combines an estimator, a parameter space, a sampling method, a cross-validation scheme and a score function.
- **Validation curves**: `validation_curve` plots one hyperparameter against training and validation scores. Both low means underfitting; high training with low validation means overfitting.
- **One-hot encoding** with `OneHotEncoder` for categorical columns.
- **Dataset generators** for artificial data of controlled size and complexity.
- **PCA**: standardise with `StandardScaler`, then `PCA(n_components=2)` and `fit_transform`, using explained variance to choose how many dimensions to keep.

He adds statsmodels for statistical models, linear fits and exploratory analysis.

## Deep learning: TensorFlow, Keras, PyTorch, Theano

TensorFlow builds networks out of tensors and has grown an ecosystem, including TensorFlow Lite for phones and IoT devices; since 2.0, Keras is its main high-level API and, he suggests, the best starting point for beginners, with the Sequential API for a simple stack of layers. His comparison table puts Keras as simple and readable but slower, with TensorFlow and PyTorch fast but harder to read. He closes with Theano, its NumPy integration, transparent GPU use and symbolic differentiation, and the extensions built on it.

## Who should watch

Python developers moving into data science who want one tour of the tools and the order in which they are used, and scikit-learn users who have never touched pipelines or validation curves. Seasoned ML engineers will know most of it.

## Related Conf42 talks

- Alex Smolyak on [data science and machine learning for wastewater intelligence](https://www.conf42.com/Python_2023_Alex_Smolyak_data_science_machine_learning_wastewater_intelligence) at Conf42 Python 2023.
- Matt Harrison on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) at Conf42 Python 2021.
- Milecia McGregor on [reproducible experiments for better ML models](https://www.conf42.com/Python_2022_Milecia_McGregor_reproducible_experiments_better_ml_models) at Conf42 Python 2022.

[Watch Jose Manuel Ortega's talk](https://www.conf42.com/Python_2023_Jose_Manuel_Ortega_tips_tricks_data_science_projects)

[Watch the talk on YouTube](https://youtu.be/UAumYwcnxd8).

## Watch the talk

[Tips and tricks for data science projects with Python](https://www.conf42.com/Python_2023_Jose_Manuel_Ortega_tips_tricks_data_science_projects) at Conf42 Python 2023.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
