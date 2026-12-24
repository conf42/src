# OCR accuracy is won in preprocessing and post-processing

Conf42 Blog, 2026-12-04. https://www.conf42.com/blog/golang2025/ocr-pipeline-preprocessing-to-postprocessing

In short: Mohit Sachdeva at Conf42 Golang 2025 walks through the OCR pipeline, from binarisation and deskewing to contextual correction, and its use in four industries.

The model that recognises characters gets the credit, but the cleanup before and after it decides whether an OCR system is usable. At Conf42 Golang 2025, Mohit Sachdeva, who has 17 years in IT, walked through how optical character recognition works stage by stage and where it pays off in healthcare, finance, legal and education.

It's an explainer, and a friendly one: Mohit stops to define the jargon on his own slides. Go doesn't come up, so this is for people who want to understand OCR rather than implement it in a particular language.

## Stage one: make the image worth reading

Preprocessing gets the most detail, and rightly. Mohit breaks it into four steps:

- **Binarisation:** greyscale to black and white with adaptive thresholding, so uneven lighting doesn't wipe out half a page.
- **Orientation correction:** detecting and fixing skew with the Hough transform and projection-profile analysis.
- **Noise reduction:** median filtering, Gaussian smoothing and morphological operations (erosion, dilation, opening, closing) to remove specks and artefacts.
- **Resolution enhancement:** super-resolution and interpolation for low-resolution scans.

He reports that preprocessing alone lifts accuracy substantially and cuts error rates sharply on degraded documents. Anyone who has fed a phone photo of a crumpled receipt into an OCR engine will believe him without the percentages.

## Stage two: features, segments, patterns

Feature extraction turns pixels into recognisable traits: geometric features such as strokes, angles and shapes, and topological ones such as holes, endpoints and junctions. Character segmentation isolates characters with connected-component analysis and clustering, which also helps with vertical and horizontal text. Recognition then uses template matching, adaptive algorithms, neural networks and multiple classifiers voting on the answer.

## Stage three: context fixes what pixels can't

Post-processing is the stage Mohit calls the one that takes OCR from functional to exceptional. Contextual understanding and probabilistic analysis correct the raw output, so a smudged character inside a known word or field format gets resolved. He credits this stage with the largest error reduction of the pipeline.

That matches practice: the cheapest accuracy gain is often a dictionary, a field schema or a checksum rather than a bigger model.

## Four industries, one comparison table

The application half covers:

- **Healthcare:** digitising patient records, prescriptions and insurance forms; giving clinicians fast access to history in emergencies; lab results handled with HIPAA compliance in mind.
- **Finance:** faster audit preparation, real-time flagging of regulatory issues, quicker customer identification and onboarding.
- **Legal:** digitising contracts and case files, faster discovery for litigation, easier legal research across historical documents.
- **Education:** text-to-speech for visually impaired readers, searchable archives, and help grading handwritten assignments.

He compares the sectors on efficiency, accuracy, time saved and satisfaction, with finance leading most columns and education scoring high on satisfaction despite lower efficiency. The figures aren't attributed to specific studies, so read the table as a relative picture.

## Where it goes next

The outlook is deeper integration with deep learning for feature extraction, multilingual recognition across scripts, edge deployment on constrained devices, better handling of document variation, and stronger security for sensitive content. His closing point is that OCR is heading beyond character recognition toward contextual understanding and analytics.

## Who should watch

Developers and analysts about to build or buy document processing who want the pipeline vocabulary, and product people who need to know why a vendor's demo document looks cleaner than theirs. Computer-vision engineers can skip it.

## Related Conf42 talks

- [Vladimir Pesterev on extracting structured data from images with OCR and an LLM](https://www.conf42.com/Prompt_Engineering_2024_Vladimir_Pesterev_ocr_llm_data), the modern post-processing stage.
- [Argo Saakyan on cascade models in computer vision](https://www.conf42.com/Machine_Learning_2023_Argo_Saakyan_cascade_models_computer_vision_accuracy_performance), chaining models to trade accuracy against speed.
- [Pratim Bhosale on speech-to-text transcription with Go and Whisper](https://www.conf42.com/Golang_2023_Pratim_Bhosale_speechtotext_transcriptions_whisper), recognition for audio instead of pixels.

[Watch Mohit Sachdeva's talk](https://www.conf42.com/Golang_2025_Mohit_Sachdeva_ocr_ai_automation)

[Watch the talk on YouTube](https://youtu.be/6gzREjHAR2o).

## Watch the talk

[Optimizing Business Operations with AI-Driven OCR: Enhancing Efficiency, Accuracy, and Compliance](https://www.conf42.com/Golang_2025_Mohit_Sachdeva_ocr_ai_automation) at Conf42 Golang 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
