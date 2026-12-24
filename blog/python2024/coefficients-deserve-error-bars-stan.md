# Your logistic regression has opinions. Bayes makes it show its doubts

Conf42 Blog, 2026-12-16. https://www.conf42.com/blog/python2024/coefficients-deserve-error-bars-stan

In short: Salman Saeed Khan (Afiniti Europe Technologies) at Conf42 Python 2024 on probabilistic programming and why coefficients should be distributions

A logistic regression hands you one number per coefficient and no hint of how sure it is. At Conf42 Python 2024, Salman Saeed Khan, Associate Director at Afiniti Europe Technologies, gives a compact introduction to probabilistic programming: treat unknown parameters as random variables, sample their posterior with MCMC, and get predictions that come with their own uncertainty. The demo fits the same small model twice, once the classic way and once in Stan from Python.

It is a short, theory-first talk. One note on scope: the abstract promises PyMC3, but the demo in the recording is built with Stan.

## What is wrong with point estimates?

Salman lists four gaps in conventional machine learning. As Salman Saeed Khan said at Conf42 Python 2024, "the fundamental challenge in conventional machine learning and AI techniques is the lack of uncertainty quantification." Models give a single answer without saying how reliable it is. They are data hungry and want correctly labelled data. They have no framework for encoding expert domain knowledge or prior beliefs. And they keep getting more opaque while the public asks for more accountability on decisions derived from data and AI.

What he wants instead is a framework that encodes expert knowledge, copes with limited data, returns predictions with their uncertainty and stays explainable.

## Frequentist versus Bayesian, in one paragraph

In the frequentist view, parameters are fixed unknown constants, and uncertainty lives in the data-generation process, handled through confidence intervals and p-values about long-run frequencies. In the Bayesian view, parameters are random variables with probability distributions, so the uncertainty sits in the parameter itself. Bayes' theorem does the bookkeeping: start from a prior, multiply by the likelihood of the observed data, and divide by the marginal likelihood, which is the normalising constant that keeps the posterior a proper distribution.

The difference shows up at prediction time. Non-Bayesian inference picks the parameter value that maximises the likelihood and predicts with that single value. Bayesian inference predicts by averaging over the whole posterior distribution.

## Why do you need MCMC?

Because the normalising integral is usually intractable. In a high-dimensional parameter space there is no closed-form posterior, and numerical integration is too expensive. The workaround is to stop computing the posterior and start sampling from it: "So if we are able to sample from this posterior distribution, we effectively have its posterior distribution," he said. With N samples, a prediction is just the average of the predictions under each sample.

Markov chain Monte Carlo does the sampling: build a Markov chain whose equilibrium distribution is the posterior and record its states. The talk lists the usual samplers: Metropolis-Hastings, Gibbs, Hamiltonian Monte Carlo, the No-U-Turn Sampler and Sequential Monte Carlo.

That leads to his definition. In his words, "probabilistic programming is merely a programming framework for bayesian statistics." The workflow has three steps: identify the unknown parameters and give them priors (that is where expert knowledge goes in), specify the likelihood of the observed data as a function of those parameters, then run a suitable sampler to get chains that approximate the posterior.

## The demo: height, weight and a binary label

The dataset holds height, weight and a binary is-female flag for a population sample. First comes a standard logistic regression, which returns a coefficient each for height and weight and nothing about their range.

Then the same problem in Stan. Salman walks through the program's blocks (data, transformed data, parameters, transformed parameters, model, generated quantities), of which a simple model needs only a few. The model block sets priors on the intercept and the two coefficients, then a Bernoulli-logit likelihood on the binary target. From Python he compiles the model, passes the data as a dictionary, runs the MCMC sampler and gets a series of samples for every parameter. From those you can read the mean, median and spread of each coefficient, and predictions can use the full distribution instead of a single number, so each prediction carries its own uncertainty.

## Who should watch

Python developers and data scientists who know scikit-learn and have heard Bayesian methods are worth the bother but never saw the bridge from Bayes' theorem to working code. Experienced Stan or PyMC users won't find new material; it is an introduction, and the Stan documentation is where he sends you for more complex models.

For more on uncertainty, try [Andrei Stroganov and Andrei Visochan on fast confidence estimation for classification and regression models](https://www.conf42.com/Machine_Learning_2025_Andrei_Stroganov_Andrei_Visochan_estimation_regression_confidence) and [Jose Manuel Ortega's tips and tricks for data science projects with Python](https://www.conf42.com/Python_2023_Jose_Manuel_Ortega_tips_tricks_data_science_projects).

[Watch Salman Saeed Khan's talk](https://www.conf42.com/Python_2024_Salman_Saeed_Khan_probabilistic_programming)

[Watch the talk on YouTube](https://youtu.be/bH8XA9zIpwk).

## Watch the talk

[Probabilistic Programming in Python](https://www.conf42.com/Python_2024_Salman_Saeed_Khan_probabilistic_programming) at Conf42 Python 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
