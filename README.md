# Machine learning investigations

My AIPI 590 coursework at Duke University, organized around questions about model explanations, hidden representations, and adversarial robustness. The four investigations bring together work previously published in separate repositories.

| Investigation | Question | Start here |
| --- | --- | --- |
| [Adversarial patches](adversarial-patches/) | How do targeted image patches change a pretrained classifier's predictions? | [Notebook](adversarial-patches/adversarial-ai-example-notebooks/adversarial_attacks_patches.ipynb) |
| [Explainability decathlon](explainability-decathlon/) | Which explanation questions can counterfactual methods answer, and where do they fall short? | [Notebook](explainability-decathlon/xai_decathlon.ipynb) |
| [Recidivism explanations](recidivism-explanations/) | How do SHAP and LIME explain the same classroom prediction? | [Notebook](recidivism-explanations/machine_learning_court.ipynb) |
| [Mechanistic interpretability](mechanistic-interpretability/) | What changes when a hidden neuron is turned off? | [Investigation](mechanistic-interpretability/mechanistic_investigation.ipynb) |

## Run a module

Clone this repository, open the investigation's folder, and follow its README. Each module has its own dependencies; create a separate Python environment for each one. The notebooks retain their saved outputs for reading on GitHub. The patch experiments download data and pretrained weights and benefit from a GPU; the other READMEs explain their data and runtime requirements.

## Context and attribution

These are course investigations, including extensions of supplied teaching notebooks. The patch tutorial credits Phillip Lippe and Dr. Brinnae Bent. The decathlon and ML Court notebooks link to the AIPI 590 course materials. The mechanistic investigation builds on a team starter exercise. See [CREDITS.md](CREDITS.md) for sources and the scope of the work.

Each original repository's complete Git history is retained through an unsquashed subtree import. [sources.json](sources.json) records the exact imported commits. Existing notebook references and copyright or license notices remain in place; this collection does not apply a new blanket license to the imported material.

[Ammy Lin](https://github.com/ammylin) · [Project writeups](https://ammylin.com/projects/) · [Teaching materials](https://github.com/ammylin/data-engineering-teaching)
