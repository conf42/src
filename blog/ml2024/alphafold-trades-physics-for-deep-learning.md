# Protein folding went from supercomputers to transformers

Conf42 Blog, 2026-12-14. https://www.conf42.com/blog/ml2024/alphafold-trades-physics-for-deep-learning

In short: Iaroslav Geraskin (TikTok) at Conf42 Machine Learning 2024 on how deep learning replaced slow physics simulation in protein structure prediction

Predicting how a protein folds used to mean renting time on a supercomputer and waiting. At Conf42 Machine Learning 2024, Iaroslav Geraskin, a machine learning engineer at TikTok with a master's in computational biology and a year spent on antibody structure prediction for drug discovery, traces how the field moved from physics simulation to statistics to end-to-end deep learning, and why the physics never quite went away.

It's a compact history lesson with a clear argument: each generation of methods used more evolutionary information, ran faster, and borrowed more from image and text models.

## Why predict structure at all?

A protein is a chain of amino acids, and its function depends on the 3D shape that chain folds into. Getting the sequence is cheap; getting the structure experimentally is hard. So if you want to run computer experiments, say designing an enzyme that speeds up plastic breakdown, or understanding how antibodies bind to the coronavirus spike protein, you first need a predicted structure.

The key extra signal is the multiple sequence alignment (MSA): line up similar proteins from a database and look at which positions change together. If one position flips its charge and a distant position flips too, they are probably close in 3D space, even if they are far apart in the sequence.

## Physics is a three-body problem with thousands of bodies

Geraskin explains why molecular dynamics is so expensive by pointing at the three-body problem: even three interacting particles have no closed-form solution, and the system is chaotic. Simulating a protein means taking lots of small steps under forces that depend on atom coordinates, on high-performance hardware. The upside is trajectory analysis: you see how the protein moves, not just where it ends up.

The workarounds came in two flavours. Homology modeling stitches fragments of known structures with similar sequences into a good first guess, so the simulation starts closer to the answer. Statistical potentials use observed structures to penalise unlikely positions, but those statistics only hold within a protein family.

## Where deep learning took over

"And that's where deep learning comes in," Iaroslav Geraskin said at Conf42 Machine Learning 2024. AlphaFold 1 used convolutional networks on MSA features, encoded like a 2D picture, to predict a distribution over distances between pairs of residues. Physics-based folding then ran much faster because it knew which positions were likely.

AlphaFold 2 went further: templates plus MSA in, transformers in the middle, and a structure module that predicts angles and distances directly, end to end, with no iterative simulation. Protein language models do something similar with a single sequence, compressing evolutionary knowledge from a large database into an LLM and training a small network to predict geometry. AlphaFold 3, released the month he recorded the talk, adds a diffusion module and handles ligands, DNA and other molecules that proteins bind to.

## The physics still earns its keep

"Physics based methods are not dead still," Iaroslav Geraskin said at Conf42 Machine Learning 2024. Deep learning models don't know physics, so their output can be locally wrong; a few iterations of physics-based refinement relax the structure into something more natural. And if you need trajectories, simulation is still the only option.

His conclusion: the hard problem now is getting more data sources into a single model, and the tools keep arriving from elsewhere, with transformers, diffusion and convolutional networks all trickling down from images and text into biology.

## Who should watch

ML engineers curious about what AlphaFold actually does, and anyone who wants the bridge between classic computational biology and modern architectures in under half an hour. It's an overview talk: no code, no benchmarks, just a clean map of the methods.

## Related Conf42 talks

- Stephen Batifol on [how vector databases work](https://www.conf42.com/Machine_Learning_2024_Stephen_Batifol_vector_databases_work), including molecular similarity search, at the same event.
- Michal Mikolajczak on [generative models](https://www.conf42.com/Machine_Learning_2024_Michal_Mikolajczak_unveiling_tomorrow_generative) at Conf42 Machine Learning 2024.
- Yogesh Seenichamy on [ML in healthcare](https://www.conf42.com/Machine_Learning_2023_Yogesh_Seenichamy_ml_healthcare) at Conf42 Machine Learning 2023.

[Watch Iaroslav Geraskin's talk](https://www.conf42.com/Machine_Learning_2024_Iaroslav_Geraskin_deep_learning_protein)

[Watch the talk on YouTube](https://youtu.be/Sh6XGv1T9Yg).

## Watch the talk

[Deep Learning for Protein Structure Prediction](https://www.conf42.com/Machine_Learning_2024_Iaroslav_Geraskin_deep_learning_protein) at Conf42 Machine Learning 2024.

Written with AI from the talk. Something wrong? Tell us: mark@conf42.com
