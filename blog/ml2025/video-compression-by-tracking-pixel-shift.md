# Compressing video by tracking where the pixels went

Conf42 Blog, 2026-11-29. https://www.conf42.com/blog/ml2025/video-compression-by-tracking-pixel-shift

In short: Expedia's Hitesh Saai Mananchery at Conf42 Machine Learning 2025 on R2S, an ML compression method that drops pixels a point tracker says are redundant.

If the camera pans four pixels to the right, the next frame only contains a four-pixel-wide strip of anything new. Hitesh Saai Mananchery, Senior Machine Learning Engineer at Expedia Group, built a compression method on that observation and presented it at Conf42 Machine Learning 2025. R2S, Redundancy Removal using Shift, uses a learned point tracker to work out how far each frame moved, stores only the new pixels and rebuilds the rest from the previous frame on decode.

This is a research talk about a proof of concept, backed by a paper on arXiv (2406.19630), and Mananchery is clear about what works today and what is still future work.

## Why bother when H.265 exists

He frames it with scale: video is around 85% of internet traffic, and social media alone pushes petabytes into cloud storage every day. Established codecs (H.264, H.265, AV1, VP8) are rule-based and lossy. The ML research thread (autoencoders, VAEs, deep contextual networks) is attractive because a learned approach can work across video formats and isn't tied to one framework. R2S is also lossy; the question is whether the loss is visible.

## Track a pixel, not an object

The mechanism uses Persistent Independent Particles, PIPs, an existing point-tracking model, and its successor PIPs++. Pick an arbitrary point in the first frame and track it frame by frame. The displacement tells you which region of the next frame is new and which is a shifted copy of what you already stored. The redundant region is zeroed out, and its coordinates go into a side array. Decoding reverses it: the first frame is always stored intact, and each subsequent frame is rebuilt by pulling the redundant region from the previous reconstructed frame using those coordinates.

His demo tracks the nose of a running dog, which is a good reminder that the method follows pixels rather than recognising objects.

## Single point now, grids later

The proof of concept uses single-point trajectories, which work when the scene is static and the camera moves. Moving objects with a moving camera need multi-point trajectories: an 8x8 grid of tracked points that separates camera motion from object motion. That is the next paper, alongside object masking and similarity-search approaches for reusing pixels.

## The numbers, and the trade-off

Results from the single-point version: about 15 ms per frame to compress, frames shrinking from around 238 KB to 36 KB, and roughly 84% size reduction at about 4% loss. The interesting trade-off is in the prediction window. Predicting across eight frames at once is faster and compresses harder, but tracking accuracy falls and loss climbs steeply; one frame at a time keeps loss near 4%. It is also slow for now: a two-minute video takes around a minute to compress, so this is a storage-side idea, not a live-streaming one.

Mananchery's closing point is a neat inversion: ML consumes enormous amounts of stored data, so it may as well help store that data more cheaply.

## Who should watch

Computer vision and ML engineers curious about learned compression, and media or storage teams wondering what the research looks like below the codec layer. Expect diagrams and results, not production code.

## Related Conf42 talks

- Aleem Khan on [sending metadata instead of video from existing CCTV](https://www.conf42.com/MLOps_2026_Aleem_Khan_cctv_vision_metadata), another way to move fewer pixels.
- Anton Solomonov on [a production computer vision system for warehouse receiving](https://www.conf42.com/Cloud_Native_2026_Anton_Solomonov_computer_vision_verification).
- Waseem Syed on [LLM-enhanced multimodal AI for audio and video](https://www.conf42.com/Large_Language_Models_LLMs_2025_Waseem_Syed_multimodal_audio_video).

[Watch Hitesh Saai Mananchery's talk](https://www.conf42.com/Machine_Learning_2025_Hitesh_Saai_Mananchery_compression_pixel_video)

[Watch the talk on YouTube](https://youtu.be/PUdtZnEgdkM).

## Watch the talk

[Optimal Video Compression Using Pixel Shift Tracking](https://www.conf42.com/Machine_Learning_2025_Hitesh_Saai_Mananchery_compression_pixel_video) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
