# Frugal image pipelines start with the file format

Conf42 Blog, 2026-12-12. https://www.conf42.com/blog/platform2024/frugal-image-pipelines-formats-to-parallelism

In short: Anna Heng Chi (Amazon) at Conf42 Platform Engineering 2024 on cutting image pipeline cost with formats, adaptive compression, serverless and parallelism

The cheapest byte to process is the one you never stored. At Conf42 Platform Engineering 2024, Anna Heng Chi, Software Engineer at Amazon, walks through how to build image data pipelines that are fast without being expensive, drawing on her work at Amazon. The order of her advice is the useful part: pick formats and compression before you reach for more compute, then go serverless and parallel, then measure everything.

## Why are image pipelines expensive?

Images now feed medical imaging, object recognition for autonomous vehicles, product search in e-commerce, social media, and increasingly multimodal AI training. At that scale four things bite: storage cost, intensive computation, long processing times that can bottleneck real-time applications, and network bandwidth for moving the data around. Her goals for a frugal pipeline follow directly: minimise processing time, optimise resource use, reduce storage costs.

## Which format, and how much compression?

The first decision is the format. JPEG is lossy with adjustable compression, a good balance for photographs and complex colour gradients, and supported everywhere. PNG is lossless, keeps quality through repeated edits and handles transparency, so it suits logos, icons and graphics. The next generation squeezes harder: WebP from Google (lossy and lossless), HEIC from Apple (built on HEVC), and AVIF, based on the AV1 codec, which promises better compression than both but is still early in adoption.

The rule underneath is the size-versus-fidelity trade-off. Lossy fits where minor quality loss is acceptable; lossless is for cases where fidelity is critical, such as medical imaging and archives. She recommends established compression libraries over custom code, for their optimised algorithms and hardware acceleration.

The smartest idea in the talk is adaptive compression: analyse the image, then compress regions differently, "such as smooth background can be compressed more, while faces and edges need to compress less to preserve the visual quality," Anna Heng Chi said at Conf42 Platform Engineering 2024. Smaller files, same perceived quality, lower storage and bandwidth bills.

## What does the cloud side look like?

Object storage (Amazon S3, Google Cloud Storage, Azure Blob Storage) for scalable, durable, pay-as-you-go storage. Serverless functions, mostly AWS Lambda in her case, for on-demand resizing, thumbnail generation and format conversion. Managed vision APIs, mainly Amazon Rekognition (Google Cloud Vision and Azure offer the same), for object detection, classification, facial recognition and content moderation, which saves building and maintaining your own models.

For cost: spot instances for spare capacity, right-sizing, reserved instances for steady load, usage analysis, and budget alerts for when spend crosses a limit, "which can happen quite often," she adds.

## How do you scale the processing?

Two kinds of parallelism. Data parallelism splits the image set into chunks processed across many nodes. Task parallelism splits the work itself, resizing, filtering and feature extraction, into independent subtasks that run concurrently and are synchronised at the end if needed. The frameworks she names are Apache Spark, Dask for parallel Python, and Ray for parallelising Python and ML workloads, with Docker and Kubernetes for packaging and running the pipeline reliably across machines.

Then keep optimising: profile each stage to find bottlenecks, improve algorithms, move heavy work to GPUs or accelerators, tune parameters, and cache results of expensive transformations and feature extractions that run repeatedly on the same images, plus memoisation of function calls. Her team tracks usage and cost with Amazon CloudWatch, and the numbers end up in leadership meetings.

She closes on ethics: privacy, bias and transparency in image processing, which her team weighs case by case against the benefit to the customers of those images.

## Who should watch

Engineers starting out on a large image dataset, or inheriting a pipeline whose bill is growing faster than its throughput. It is a broad survey of options rather than one architecture with benchmarks, and a good checklist.

## Related Conf42 talks

- Anant Kumar on [Apache Spark clusters](https://www.conf42.com/Cloud_Native_2025_Anant_Kumar_apache_spark_clusters) at Conf42 Cloud Native 2025.
- Shannon Lal on [image search with Python](https://www.conf42.com/Python_2025_Shannon_Lal_image_search_python) at Conf42 Python 2025.
- Sharon Yelenik on [personalising images with AI-powered features](https://www.conf42.com/Python_2024_Sharon_Yelenik_personalizing_images_aipowered_features).

[Watch Anna Heng Chi's talk](https://www.conf42.com/Platform_Engineering_2024_Anna_Heng_Chi_image_data_processing)

[Watch the talk on YouTube](https://youtu.be/NlnxbcQ69jE).

## Watch the talk

[Building Efficient and Frugal Image Data Processing Pipelines](https://www.conf42.com/Platform_Engineering_2024_Anna_Heng_Chi_image_data_processing) at Conf42 Platform Engineering 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
