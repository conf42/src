# Your notebook is a spreadsheet; DVC turns it into a pipeline

Conf42 Blog, 2026-12-13. https://www.conf42.com/blog/ml2024/dvc-pipeline-notebook-to-hugging-face

In short: Tomas Fernandez (Semaphore) at Conf42 Machine Learning 2024 on taking a cats-vs-dogs model from Jupyter to Hugging Face with DVC and CI/CD

Git can't hold 800 MB of training images, but it can hold a hash of them, and that one trick is most of MLOps. Tomas Fernandez, Technical Editor at Semaphore, used his [Conf42 Machine Learning 2024](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) talk to take a ResNet-34 cats-or-dogs classifier out of a Kaggle notebook and into an automatically deployed Streamlit app on Hugging Face, using DVC for data and pipelines, an S3 bucket as shared cache, and CI/CD for the rest. Everything is open source or free.

It is a hands-on demo, based on a workshop his team ran in Belgrade, and it assumes you already know the machine learning part.

## What's wrong with shipping from Jupyter?

Nothing, until you try. "The main problem I think Jupyter notebook have is that they work like Excel, they work great in your machine," Tomas Fernandez said at Conf42 Machine Learning 2024. Great for exploration, unworkable as a deployment artefact. So step one is moving the notebook's code into plain Python scripts with small changes, and step two is dealing with the data.

His four reasons for bothering: less manual work, the ability to scale onto bigger machines, consistency, and traceability, meaning you know exactly which data and parameters produced which model.

## How does DVC track data without storing it in Git?

The Oxford-IIIT Pets subset he uses is about 800 MB as a tarball, enough to hit Git limits quickly even with large file support. Running dvc add on it writes a small .dvc pointer file holding the hash, size and path, adds the original to .gitignore, and moves the real file into a local cache, linking it back into the working directory (reflinks on macOS, so nothing is duplicated). You commit the pointer, not the data. Different branches can point at different datasets, and dvc checkout swaps the right files in from the cache.

## Why treat ML pipelines like Makefiles?

Because that's what they are. "Pipelines are like make files for machine learning," as he put it. Each stage in dvc.yaml declares its dependencies, outputs, metrics and plots, and the command to run. He builds three:

- **prepare** unpacks the tarball into individual images.
- **train** fine-tunes the pretrained network and outputs the model plus a confusion matrix, top losses and fine-tuning plots, declared as plots so DVC can compare them across runs.
- **test** loads the model, runs predictions on images from Wikipedia and passes or fails on its exit code.

dvc repro runs only what changed, and dvc.lock records the hashes of inputs, outputs and scripts. Delete a model file or a plot and the next repro restores it from the cache instead of retraining. Training on his laptop took about 15 minutes, a cost you pay once rather than on every run. The slides show the split: 1,293 training images and 554 for validation.

## How do teammates share the cache?

Add a DVC remote, here an S3 bucket created for the demo, set it as the default, and dvc push uploads the cache. The team workflow then becomes: git pull, dvc pull, dvc repro, commit dvc.lock and dvc.yaml, git push, dvc push. Everyone shares one cache with every iteration anyone has run.

## What does CI/CD add?

Automation all the way out. In Semaphore (he works there and says so, while pointing out any CI tool will do), the shared setup installs DVC and pulls the cache; a train job runs repro and pushes new models back to the remote; a test job runs the test stage. Two delivery pipelines follow: one builds a Docker image (non-root user, models plus Streamlit app) and pushes it to Docker Hub, the other deploys to a Hugging Face Space over SSH, since Spaces are Git plus LFS underneath.

The local Streamlit app was 99% sure his freshly woken cat was a cat. The Hugging Face version, deployed only by a push, agreed.

## Who should watch

Data scientists whose models live in notebooks and who want the shortest credible path to reproducible, automated deployment, and DevOps engineers asked to support ML teams. Experienced MLOps folks won't find surprises, but the DVC cache explanation is one of the clearest around.

## Related Conf42 talks

- Milecia McGregor on [reproducible experiments for better ML models](https://www.conf42.com/Python_2022_Milecia_McGregor_reproducible_experiments_better_ml_models) at Conf42 Python 2022.
- Noa Goldman's [hitchhiker's guide to MLOps](https://www.conf42.com/Machine_Learning_2023_Noa_Goldman_hitchhiker_guide_mlops_experience) at Conf42 Machine Learning 2023.
- Julien Simon on [Hugging Face](https://www.conf42.com/Machine_Learning_2022_Julien_Simon_hugging_face) at Conf42 Machine Learning 2022.

[Watch the talk on YouTube](https://youtu.be/bddiQ21qrKY).

## Watch the talk

[MLOps: From Jupyter to Production](https://www.conf42.com/Machine_Learning_2024_Tomas_Fernandez_mlops_jupyter_production) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
