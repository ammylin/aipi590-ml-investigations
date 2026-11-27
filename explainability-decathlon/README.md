# Counterfactual explanations across ten events

An individual AIPI 590 trial of counterfactual explanations using a synthetic tabular risk model and a synthetic image classifier. The saved work includes boundary changes, feature sweeps, case comparisons, and patch occlusion, alongside events marked as mismatched or left unfinished.

[Read the notebook](xai_decathlon.ipynb) · [Open in Colab](https://colab.research.google.com/github/ammylin/aipi590-ml-investigations/blob/main/explainability-decathlon/xai_decathlon.ipynb)

## Setup

From the repository root:

```sh
cd explainability-decathlon
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt jupyterlab
python -m jupyter lab
```

On Windows, activate with `.venv\Scripts\Activate.ps1` in PowerShell.

Use Python 3.12. Data are generated in the notebook; no external dataset is needed. CPU execution is supported. The synthetic risk labels are classroom examples. The original results table and unfinished prompts remain visible.

## Sources

[Original repository](https://github.com/ammylin/AIPI590-decathlon-wk5) · [Credits](../CREDITS.md) · [All investigations](../README.md)
