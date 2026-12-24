# Your slow model is probably slow before it reaches the model

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/model-speed-accuracy-profile-preprocessing

In short: Ivan Popov (Abound) at Conf42 Python 2024 on balancing ML speed and accuracy, profiling preprocessing with yappi and picking XGBoost or LightGBM

A loan aggregator gives a lender a few seconds to return a quote, or the offer is not shown at all. A diagnostic model can take its time, because a doctor will. At Conf42 Python 2024, Ivan Popov, Data Scientist at Abound in London, argued that commercial ML is a trade between speed and accuracy set by the business, and that when a decent model is too slow, the first place to look is the data preprocessing code, not the GPU budget.

It is a practical, generalist talk for working data scientists: how to decide which side of the trade you are on, then a toolbox of fixes in plain Python.

## Who decides between speed and accuracy?

The business does. He uses accuracy as an umbrella for every quality metric (F1, ROC AUC, IoU) and names three levers that move both it and latency: model architecture complexity, the amount and quality of input data, and hardware. His examples sit on a spectrum:

- **Loans**: speed first. The quote is rarely final; underwriters review it later.
- **E-commerce recommendations**: a strict balance. Too slow and the customer leaves; too wrong and you lose the sale. As Ivan Popov said at Conf42 Python 2024: "Imagine a heavy metal fan getting Taylor Swift tickets as a recommendation."
- **Medical diagnosis**: accuracy first.

To place your own model, ask what it is for, whether it is internal or customer facing, which outcome and KPIs it serves, and what its users expect. As a rule of thumb, customer-facing models (recommenders, chatbots) lean toward speed, while internal analytics such as financial forecasting or supply-chain predictions can run overnight and should be right. He adds that the rule bends: some internal tools need speed too.

## Can money fix it?

Partly. Better CPUs and GPUs speed up inference without touching accuracy, but large spending can buy a small gain, and budgets are finite. And hardware does not fix bad data, poor feature selection, or an architecture that overfits or underfits. His example of a bad architecture choice: a fully connected network for image segmentation, where every pixel is a feature and every neuron connects to every neuron in the next layer.

## Start with the data

The first fix is a good dataset with clean labels. For a handwritten digit classifier, that means many writers and styles and a balanced distribution of digits; one writer's handwriting, or missing digits, produces a model that cannot generalise. Smaller and clean beats larger and dirty, since augmentation can grow a good dataset later.

## Find the bottleneck with a profiler

Preprocessing is where most of the code gets written, and he calls it one of the biggest sources of inefficiency. Training-time preprocessing does not slow inference, but inference data has to go through the same steps. Wrapping functions in `time()` stops working once the pipeline spans many classes and files, so he reaches for a profiler: cProfile, or his choice, yappi, which is written in C, fast, and profiles asynchronous code. His reading guide: use wall time for async code, watch `ncall` for functions called far more often than expected, `tsub` for time spent in a function excluding its sub-calls, and `ttot` for the total.

The usual suspects it finds:

- **pandas `.apply()`**, which does not vectorise and returns new objects. For one column, use a built-in vectorised operation, such as multiplying the column by two directly. For several columns, avoid `apply(axis=1)`: write a function over NumPy arrays and call it on the series' `.values`.
- **Repeated calculations**: if a value depends on metadata like city or car type, compute it once per group, not once per row.
- **pandas where NumPy would do.** NumPy is written in C and wins on efficiency.

## Fewer features, simpler models

Feature selection is the last preprocessing step and affects both speed and accuracy: more data points is good, more columns per data point often is not. He uses SHAP values, a game-theoretic, model-agnostic measure of each feature's contribution, ranked by magnitude rather than sign, to drop the weak features. The `shap` package does the maths and the plots; they are cheapest to compute on simpler models like gradient-boosted trees.

That leads to his last point: most business problems do not need an LLM or a transformer. XGBoost (around since 2014, flexible, sparse-data friendly, with its DMatrix structure and regularisation) grows trees level by level, which can be slower on large datasets. LightGBM grows leaf-wise, is often much faster on large data and handles categorical features natively, at the cost of more memory. There is no universal winner. Both train quickly, so test both and let the results decide.

## Who should watch

Data scientists shipping their first customer-facing model, and engineers inheriting a pandas-heavy inference path that is mysteriously slow. If you already profile your pipelines, the business-framing half is the new part.

## Related Conf42 talks

- Matt Harrison on [idiomatic pandas](https://www.conf42.com/Python_2021_Matt_Harrison_Idiomatic_Pandas) at Conf42 Python 2021.
- Yonatan Goldschmidt on [low-overhead application profiling with eBPF](https://www.conf42.com/Python_2022_Yonatan_Goldschmidt_low_overhead_application_profiling_using_ebpf) at Conf42 Python 2022.
- Aditya Lohia on [deploying ML solutions with low latency](https://www.conf42.com/Machine_Learning_2021_Aditya_Lohia_Deploying_ML_solutions_low_latency) at Conf42 Machine Learning 2021.

[Watch Ivan Popov's talk](https://www.conf42.com/Python_2024_Ivan_Popov_speed_accuracy_model_development)

[Watch the talk on YouTube](https://youtu.be/U7DS7PQWw4w).

## Watch the talk

[Balancing speed and accuracy in model development](https://www.conf42.com/Python_2024_Ivan_Popov_speed_accuracy_model_development) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
