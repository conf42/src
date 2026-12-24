# An HD camera and LED on a 5 mm tip change flexible endoscopy

Conf42 Blog, 2026-11-28. https://www.conf42.com/blog/ml2025/hd-flexible-endoscopy-camera-on-the-tip

In short: Santosh Suresh (Johnson & Johnson) at Conf42 Machine Learning 2025 on CMOS sensors, LED-on-tip lighting and imaging modes in modern flexible endoscopes.

Any computer vision model is only as good as the camera feeding it, and inside a human lung that camera has to fit on the tip of a tube. At Conf42 Machine Learning 2025, [Santosh Suresh](https://www.conf42.com/Machine_Learning_2025_Santosh_Suresh_flexible_endoscopy), Principal Engineer at Johnson & Johnson, explains how flexible endoscopes went from fiber-optic light and small CCD sensors to HD CMOS cameras with LEDs on the tip, and what that changes for diagnosis and treatment.

Honest scope: this is a medical hardware and imaging talk at an ML conference. Machine learning appears in the future directions, as the thing all this better imaging makes possible. For ML engineers who might one day train on endoscopy video, that makes it useful background.

## From fiber bundles to an HD revolution

About ten years ago, Santosh says, the state of the art was a small CCD sensor at the tip of the scope, with light shone onto tissue through a fiber-optic bundle from an external light engine. Surgeons and pulmonologists could finally see hard-to-reach anatomy such as the lungs, but the picture had limits.

What changed is the sensor. CMOS technology brought higher resolution and better light sensitivity, so clinicians can identify and evaluate lesions with more confidence. Today's scopes deliver 1080p HD imaging with a 170-degree field of view, very low latency, and 60 frames per second, smooth enough to follow a beating pulse or trace vasculature in detail.

## Shrinking everything at once

The engineering story is miniaturisation. The endoscope tip has shrunk from 10 to 15 outer diameter to about 5, which matters a great deal for patient comfort. Small LEDs now put out on the order of five to 10 lumens across a wide cone. And the LED on the tip went from two to three millimetres to about 0.57, with the same light output.

Moving the light source into the body creates a new problem: heat next to living tissue. So the designs include heat dissipation and temperature regulation to protect the surrounding tissue from thermal exposure. Anyone who has managed thermals on a tiny board will sympathise; here the enclosure is a patient.

## Four ways to see

Santosh walks through the imaging modalities:

- **RGB**, the standard full-colour view and by far the most common, for natural colour reproduction during routine exams.
- **Near-infrared**, which reveals subsurface vascular networks and structural abnormalities.
- **Clear Pixel**, for challenging light-starved environments, keeping images usable even with bodily fluids or other obstructions in view.
- **Narrow band imaging**, an optical filter that isolates specific blue and green wavelengths to bring out mucosal surface patterns and microvascular structure for early detection of disease.

Beside the camera and LED, the tip leaves room for working tools: biopsy tools to extract a lesion, injection devices for therapeutic agents, irrigation to clear fluids, and energy delivery, such as a laser to ablate a kidney stone.

## What it does for patients and hospitals

Across gastroenterology, pulmonology, urology and ENT, he cites a 15 to 20% rise in sensitivity and specificity moving from standard to enhanced HD endoscopy. For patients, a lung biopsy can mean hours in hospital instead of days, with less pain medication and faster recovery. For institutions, he reports a 30% decrease in average procedure time, a 25% increase in daily procedures per endoscopy suite, 92% positive patient feedback, and equipment costs recovered within 16 months.

The implementation section is refreshingly practical: capital costs from tens of thousands to half a million depending on configuration, staff training, service intervals and sterilization protocols, and EMR integration for archiving images and findings.

## Where ML comes in

The future directions are where this audience perks up: machine learning for lesion detection and classification, automated analysis that flags abnormalities during procedures, robotic manipulation and autonomous navigation, single-use scopes to remove cross-contamination risk, and AR and VR for 3D mapping.

## Who should watch

ML engineers working on medical imaging who want to understand the hardware behind their data, and anyone curious how a modern endoscope works. If you want model architectures, this isn't the talk.

## Related Conf42 talks

- [Santosh Suresh on platform engineering for advanced flexible endoscopy](https://www.conf42.com/Platform_Engineering_2025_Santosh_Suresh_flexible_advanced_imaging) follows up with the infrastructure that scales this imaging.
- [Santhosh Kumar Rai on cloud-native data engineering in healthcare](https://www.conf42.com/Cloud_Native_2025_Santhosh_Kumar_Rai_data_engineering_healthcare_precision) covers the data pipelines behind AI-driven diagnosis.
- [Ramakrishna Ambati on predictive maintenance for medical diagnostic systems](https://www.conf42.com/Internet_of_Things_IoT_2025_Ramakrishna_Ambati_maintenance_predictive_medical) looks after the devices themselves.

[Watch Santosh Suresh's talk](https://www.conf42.com/Machine_Learning_2025_Santosh_Suresh_flexible_endoscopy) at Conf42 Machine Learning 2025.

[Watch the talk on YouTube](https://youtu.be/Xp7D_ijFZZ4).

## Watch the talk

[High-Definition Flexible Endoscopy: Revolutionary Advances in Minimally Invasive Diagnostics and Treatment across Medical Specialties](https://www.conf42.com/Machine_Learning_2025_Santosh_Suresh_flexible_endoscopy) at Conf42 Machine Learning 2025.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
