# CNNs do your feature engineering, if you feed them enough images

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/cnns-pytorch-mnist-dvc-experiments

In short: Milecia McGregor (Iterative) at Conf42 Machine Learning 2021 on how convolutions and max pooling work, with a PyTorch MNIST model tracked in DVC

A convolutional neural network finds its own features, which is why it beats a hand-tuned pipeline on images, and why it needs a lot more data to do it. At Conf42 Machine Learning 2021, Milecia McGregor, Developer Advocate at Iterative working on DVC, gives a compact introduction to CNNs and then builds one in PyTorch for MNIST, running the training as a DVC experiment.

It is a first talk on CNNs, not an advanced one, and it says so in its structure: neural network basics, what convolutions and max pooling do, use cases, code, takeaways. McGregor's background is mechanical and aerospace engineering, then ML work on an autonomous car that interacted with pedestrians, and CNNs are her side-project hobby.

## What does a convolution actually do?

A filter, a small matrix such as three by three, slides across the image in steps called strides. At each position it takes the dot product with the filter-sized patch under it. One row done, it drops down and repeats until the whole image is scanned. The result, the convolved feature, is a smaller representation of the image that keeps what matters: edges, large shapes, the big features that define the picture.

The point, in her framing, is context. Flatten an image to one dimension for a regular neural network and you throw away the spatial relationships. Keep two dimensions, convolve, and the network squeezes the image down to the features that matter while doing much of the preprocessing for you.

Max pooling is the second ingredient. It returns the largest value in each kernel-sized patch, which cuts the compute needed for the next layers and acts as a noise suppressant: the maximum stands for the boldest feature in that region.

## 1D, 2D or 3D?

McGregor sorts CNNs by dimension. 1D networks suit time series data, 2D networks are the standard for image labelling and classification, and 3D networks process volumes such as CT scans and MRIs, where the filter becomes a cube scanning chunks of a cube, used for things like tumour detection.

Her use cases are the classic ones: handwriting recognition, autonomous cars, parts identification on a camera line, reading digits on cheques deposited at an ATM or in a mobile app, and post offices sorting handwritten and printed addresses.

The catch she is careful to state: CNNs save you the feature engineering, but on small datasets a regular neural network can do better. Her rule of thumb is that under roughly 10,000 images you may not get the best accuracy from a CNN.

## The code is mostly knowing your data

The live demo is a small PyTorch module. One input channel, because MNIST is greyscale (RGB would need three), eight output channels, a kernel size of three and padding so the edges of each digit are not lost. Then a max pool layer, a second convolution going from eight channels to 16, linear layers, and a forward pass with ReLU activations.

The useful lesson comes from breaking it. McGregor changes the output channels from eight to nine, the kernel size, then 16 to ten, and each run fails on mismatched shapes, because the input of each convolutional layer has to match the output of the previous one. "So you see, you really have to know the data you're working with to get the right values," she says, before settling for a learning rate change that trains to 83% accuracy.

## Why run it through DVC?

Because that flailing is the job. "Pretty much all of model making and machine learning is just experimenting with different values," Milecia McGregor said at Conf42 Machine Learning 2021. DVC detects the code or hyperparameter change, reruns the training stage, and keeps a table of every experiment, so when a model gets good you can see exactly which change made it good.

Her closing advice is pragmatic: compare a few algorithms before you commit to a CNN, use existing libraries such as PyTorch or TensorFlow instead of writing the maths yourself, and break problems into reproducible steps. "You don't have to write everything from scratch to prove that you're just this great ML engineer," she adds, which is permission many of us needed in 2021 and still do.

## Who should watch

Developers who use image models without knowing what a kernel or a stride is, and anyone who wants a gentle look at experiment tracking with DVC. Practitioners who already tune CNNs for a living can skip it.

## Related Conf42 talks

- [Eduardo Dixo on object detection with CNNs and transformers on drone footage](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study), the next step up, also at Conf42 Machine Learning 2021.
- [Nicolas Metallo on ML for the ancient coins of the University of Oxford's collections](https://www.conf42.com/Machine_Learning_2021_Nicolas_Metallo_History_meets_AI_ancient_coins), an applied ML story from the same event.
- [Antje Barth on automating ML workflows with pipelines](https://www.conf42.com/Machine_Learning_2021_Antje_Barth_Automate_workflows_pipelines), for when the experiments need to become a production process.

[Watch Milecia McGregor's talk](https://www.conf42.com/Machine_Learning_2021_Milecia_McGregor_Convolutional_Neural_Networks)

[Watch the talk on YouTube](https://youtu.be/MUOrumcZvKo).

## Watch the talk

[Convolutional Neural Networks in Action](https://www.conf42.com/Machine_Learning_2021_Milecia_McGregor_Convolutional_Neural_Networks) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
