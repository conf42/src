# On drone footage, CNN detectors still beat the transformer

Conf42 Blog, 2026-12-23. https://www.conf42.com/blog/ml2021/drone-car-detection-detr-vs-cnns

In short: Eduardo Dixo (Continental) at Conf42 Machine Learning 2021 on Faster R-CNN, RetinaNet and DETR detecting cars in VisDrone aerial images

Cars seen from a drone are small, and small objects are where the Detection Transformer struggles. At Conf42 Machine Learning 2021, Eduardo Dixo, Senior Data Scientist at Continental, fine-tunes two CNN detectors and DETR on the VisDrone aerial dataset and reports a clear result: the off-the-shelf CNNs make strong baselines, while DETR does well on large cars and poorly on small and medium ones.

It is a well-structured talk that doubles as a refresher on how these architectures work, with the configuration details you need to reproduce the experiment.

## Why are drone images a hard detection problem?

Object detection means locating every object with a bounding box and classifying it, with any number of objects at different poses and scales, which makes it harder than image classification. VisDrone adds its own trouble: nearly 6,000 training images and 500 validation images captured in varied weather and lighting, different scene densities, objects at very different scales depending on altitude, and motion artifacts from moving cars or the drone itself. Boxes are annotated for occlusion and truncation. Dixo keeps one of the ten categories, cars, with applications such as road safety, traffic monitoring and finding free parking spots.

## Two stages or one?

The first model is Faster R-CNN, a two-stage detector. A backbone such as ResNet extracts high-level feature maps. A region proposal network slides over them, generating k anchor boxes per position with an objectness score and box coordinates. Region-of-interest pooling then cuts fixed-size features for each proposal and a classifier head predicts class and refined box. Proposals cut the candidate set, which removes many false positives.

Dixo uses Detectron2, the PyTorch-based detection library, with a ResNet-50 backbone and a Feature Pyramid Network, because cars appear both tiny and large and FPN builds semantic feature maps at every scale. The walkthrough covers registering a COCO-format dataset, inheriting a model config, loading pretrained weights from the Detectron2 model zoo, setting learning rate, iterations, batch size and decay steps, one class, and launching the default trainer.

The second is RetinaNet, a one-stage detector that samples a dense grid of candidate locations. One-stage detectors used to trail two-stage ones in accuracy, and RetinaNet's authors blamed class imbalance: most candidates are easy background that floods the loss. Their focal loss down-weights well-classified examples. In Detectron2 the change is mostly config.

Both reached good COCO average precision and were closely matched; RetinaNet was better on larger objects and worse on smaller ones. Data augmentation with flips and random brightness, saturation and contrast, which Detectron2 supports and libraries such as Albumentations and Kornia extend, did not improve either model, even with longer training.

## How does DETR see an image?

Dixo then builds up to transformers: encoder and decoder, multi-head self-attention, residual connections and layer norm, positional encodings because attention ignores order, and the cost that the attention matrix is quadratic in sequence length. Self-attention gives every position a global receptive field in one layer, where CNNs need deep stacks to get there.

DETR runs a CNN backbone, flattens the feature map's height and width into a sequence for the encoder, and feeds the decoder a set of learned object queries, which must outnumber the most objects any image contains. Predictions come out in parallel as a set, matched to ground truth with a bipartite, Hungarian-algorithm loss.

He uses the Hugging Face implementation, following Niels Rogge's example notebooks, with a dilated ResNet-50 backbone to raise resolution for small objects. On a V100 he caps image size at 1,100 pixels and drops batch size from four to two to avoid running out of memory.

## What the numbers say

DETR's average precision was very poor next to the CNNs: decent on large cars, very low on small and medium ones. Inference shows duplicate boxes that non-maximum suppression could remove, plus missed detections. "To conclude, we see that CNNs make for very powerful baselines," Eduardo Dixo said at Conf42 Machine Learning 2021.

His next steps: a bigger backbone such as ResNet-101, combining other public drone datasets such as UAVDT, using temporal cues from video to cut false positives, and trying newer architectures like the Swin Transformer and Focal Transformer. He expects something FPN-like to do for transformers what it did for CNNs on multi-scale detection, and sees transformers as a framework that may unify vision and language work.

## Who should watch

Computer vision engineers choosing a detector for aerial or small-object data, and anyone who wants Faster R-CNN, focal loss and DETR explained in one sitting. It is a 2021 snapshot, so treat the DETR verdict as the baseline later small-object work was measured against.

## Related Conf42 talks

- [Milecia McGregor on convolutional neural networks in action](https://www.conf42.com/Machine_Learning_2021_Milecia_McGregor_Convolutional_Neural_Networks), the gentler introduction to the backbone, also at Conf42 Machine Learning 2021.
- [Aditya Lohia on deploying ML solutions with low latency in Python](https://www.conf42.com/Machine_Learning_2021_Aditya_Lohia_Deploying_ML_solutions_low_latency), for when the detector has to run in real time.
- [Anton Solomonov on computer vision verification](https://www.conf42.com/Cloud_Native_2026_Anton_Solomonov_computer_vision_verification) at Conf42 Cloud Native 2026.

[Watch Eduardo Dixo's talk](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study)

[Watch the talk on YouTube](https://youtu.be/1s-hXnjHEHI).

## Watch the talk

[Object Detection using Transformers and CNNs - A Drone Case Study](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study) at Conf42 Machine Learning 2021.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
