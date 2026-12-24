# Finding solar-ready rooftops with image segmentation

Conf42 Blog, 2026-12-21. https://www.conf42.com/blog/ml2022/rooftop-solar-potential-from-segmentation

In short: Harika Chebrolu (Red Hat) at Conf42 Machine Learning 2022 on a computer vision pipeline that scores rooftops for solar panel installs

Working out whether a roof can carry solar panels still takes someone a day or two per building, and that slowness shows up in the bill. Harika Chebrolu, Senior Software Engineer at Red Hat, proposes at Conf42 Machine Learning 2022 a computer vision pipeline that segments rooftop images, classifies each roof, estimates the usable area, colour and material, and turns that into an energy estimate investors and utilities can act on.

It is a short talk and a solution design rather than a production case study: no dataset sizes, accuracy figures or deployment story. What it gives you is a clear sketch of how the pieces fit.

## Why is rooftop solar hard to sell?

Her problem statement is about information, not panels. Investors, policymakers and the railway and electricity departments that could fund solar lack data good enough to pick viable, cost-effective sites, so high-potential projects stay undeployed. The manual assessment of each roof is slow, and the cost lands in sales.

"This has resulted to the cost of sales taking up to 30% to 40% of the total project cost, significantly worsening the unit economics of solar projects," Harika Chebrolu said at Conf42 Machine Learning 2022.

The abstract adds the technical wrinkle: existing approaches are sensitive to noise from varying ground and climate conditions and from shadowing.

## Training and prediction, the classic split

The pipeline starts with unlabelled, unprocessed rooftop images. They are annotated (material, roof type), then cleaned: noise removal, brightening, greyscaling, watermark removal. Features are extracted, the available roof area is calculated, and the data is split 70% for training and 30% for testing. A held-back unseen set checks the trained model in the prediction phase, whose output is an energy variable that points to the best place for the panels.

## Four kinds of roof

The interesting part is the classification step. Cleaned images go through a YOLACT instance segmentation model that sorts each roof into one of four classes:

- **Flat**: no equipment, an empty plate of a roof.
- **Heavy industrial**: lots of equipment and pipework.
- **Low clutter**: a few pieces of equipment or pipes.
- **Existing solar**: panels already installed.

The segmented image then feeds three estimators. Available rooftop area comes from Mask R-CNN or a greyscale-based method, depending on the images and the accuracy needed. Colour comes from the CIE76 colour-difference formula. Material comes from k-means clustering over the annotated data. Combined with factors supplied by the electricity department, these give an energy estimate per roof.

The end product, as she describes it, is a deep vision engine that property owners and energy departments can run across a portfolio of buildings to rank roofs by return on investment and carbon reduction, instead of sending someone up a ladder for each one.

## Who should watch

Engineers curious about applied computer vision in renewables, or anyone sketching a similar geospatial scoring pipeline who wants a checklist of stages. If you need validation results or a reference implementation, this talk does not have them.

## Related Conf42 talks

- Karan Singh on an [edge-to-core data pipeline on Kubernetes for a smart city](https://www.conf42.com/Machine_Learning_2022_Karan_Singh_edgetocore_data_pipeline_kubernetes_smart_city), also at Conf42 Machine Learning 2022.
- Eduardo Dixo on [object detection with transformers and CNNs in a drone case study](https://www.conf42.com/Machine_Learning_2021_Eduardo_Dixo_Object_Detection_Transformers_CNNs_Drone_Case_Study) at Conf42 Machine Learning 2021.
- Dr Anubha Jain on [green sustainability and smart living](https://www.conf42.com/Internet_of_Things_IoT_2023_Dr_Anubha_Jain_green_sustainability_smart_living) at Conf42 Internet of Things 2023.

[Watch Harika Chebrolu's talk](https://www.conf42.com/Machine_Learning_2022_Harika_Chebrolu_ai_help_energy_Industry_accelerate_smart_green_transition)

[Watch the talk on YouTube](https://youtu.be/WGmhVr-FLRI).

## Watch the talk

[Using AI to help Energy Industry to Accelerate the Smart Green Transition](https://www.conf42.com/Machine_Learning_2022_Harika_Chebrolu_ai_help_energy_Industry_accelerate_smart_green_transition) at Conf42 Machine Learning 2022.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
