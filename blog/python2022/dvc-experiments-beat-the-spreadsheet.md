# Stop tracking ML experiments in a spreadsheet, let DVC bundle them

Conf42 Blog, 2026-12-22. https://www.conf42.com/blog/python2022/dvc-experiments-beat-the-spreadsheet

In short: Milecia McGregor (Iterative) at Conf42 Python 2022 on DVC experiments that snapshot code, data and hyperparameters so any model can be rebuilt exactly

Every data scientist has had the eureka model: great accuracy, and no idea which combination of code, data and hyperparameters produced it. At Conf42 Python 2022, Milecia McGregor, Developer Advocate at Iterative, showed how DVC experiments turn each training run into a bundle of code, data and config, so a good result can be reproduced exactly instead of reconstructed from memory.

It is a short, practical talk built around one workflow: queue a batch of hyperparameter values, run them all, compare the table, repeat. If you have ever kept a spreadsheet with a commit hash in one column and a Google Drive zip link in another, this one is for you.

## Why is experiment tracking hard in the first place?

Her framing is that the experiments pile up faster than you notice. You tune hyperparameters, spot a line of code you could change, and then fresh data arrives from production. Each change is layered onto the last, and after a few hundred runs nobody can say which state of the world produced the best model. The cost lands at deployment, as an unexplained accuracy drop or an environment difference nobody wrote down.

The fix she proposes is to treat every experiment as one bundle: the dataset, the hyperparameters, the code and, if you start from one, the model. She also covers the two classic tuning strategies the demo uses. Grid search tries every combination, so it is guaranteed to find the best one in the grid; random search samples the same value sets at random and, run for about the same time, often lands on better combinations because it covers a wider spread.

## What does DVC actually record?

DVC is open source and sits on top of Git, which she sums up as Git for your data: Git versions the code, DVC versions the data, and an experiment ties them together with the parameters. There is no library to import into your training script and no tracking server to call, a point she makes directly against MLflow's API calls. Everything runs locally, with optional remote storage on AWS, GCP or Azure.

The workflow in the demo is a handful of commands:

- `dvc exp run` runs the training script and snapshots code, data and configuration as metadata attached to the resulting model.
- `dvc exp run --queue` lines up experiments with different hyperparameter values; queued runs get their own IDs and can be pushed to a bigger machine or a GPU.
- `dvc exp run --run-all` executes the queue, and `dvc exp show` prints a table of every run with its parameters and metrics (average precision and ROC AUC in her example).
- `dvc plots diff` takes two experiment IDs and plots them side by side from the JSON or TSV metrics your training script already writes.

She runs three rounds of this, including a random-search round that turns out worse than an earlier run, which is the point: the table tells you which direction to tune next, or that it is time for a different algorithm or more data.

## The spreadsheet has to go

The closing argument is blunt. Any run in the table can be rebuilt from its experiment ID with a few DVC commands, so the bookkeeping that eats an afternoon becomes a lookup.

"Please don't use spreadsheets to keep up with your machine learning experiments when we have stuff that'll do it for you now," Milecia McGregor said at Conf42 Python 2022.

She adds a reason to care about data versioning in particular: when data drift hits production, you still have exact copies of the datasets from before the drift. And she ends with a nudge engineers need more often than they admit, that using an existing tool is not cheating and that an hour spent trying one is cheap even if it does not fit.

## Who should watch

Data scientists and ML engineers who run more than a few experiments a week and still track them by hand. It is an intro to DVC experiments, not a comparison of MLOps platforms; as a developer advocate for the company behind DVC she is open about her preference.

## Related Conf42 talks

- Rohan Mitra on [experimentation and reproducibility as a science](https://www.conf42.com/Machine_Learning_2026_Rohan_Mitra_experimentation_reproducibility_science).
- Sudheer Kumar Aluvala on [optimising hyperparameter tuning](https://www.conf42.com/Machine_Learning_2026_Sudheer_Kumar_Aluvala_optimization_hyperparameters_tuning).
- Noa Goldman's [hitchhiker's guide to MLOps](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience).

[Watch Milecia McGregor's talk](https://www.conf42.com/Python_2022_Milecia_McGregor_reproducible_experiments_better_ml_models)

[Watch the talk on YouTube](https://youtu.be/mjaHYXwubY4).

## Watch the talk

[Using Reproducible Experiments To Create Better Machine Learning Models](https://www.conf42.com/Python_2022_Milecia_McGregor_reproducible_experiments_better_ml_models) at Conf42 Python 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
