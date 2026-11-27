# Inside a four-neuron sentiment model

I follow a small sentiment model from its hidden activations to output contributions, then turn individual neurons off. In the saved run, removing neuron 2 changes five of the 32 allowed predictions. Those combinations include the training examples; this is an investigation of one seeded toy model.

[Read the notebook](mechanistic_investigation.ipynb) · [Open in Colab](https://colab.research.google.com/github/ammylin/aipi590-ml-investigations/blob/main/mechanistic-interpretability/mechanistic_investigation.ipynb)

## Setup

From the repository root:

```sh
cd mechanistic-interpretability
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt jupyterlab
python -m jupyter lab
```

On Windows, activate with `.venv\Scripts\Activate.ps1` in PowerShell.

Use Python 3.12. The investigation creates its own six-word task and reproduces training; it needs no dataset download, API key, or GPU. Run all cells in order. The two starter notebooks remain alongside the investigation, with their original attribution. New evidence files are written to the ignored `investigation/` folder.

## Sources

[Original repository](https://github.com/ammylin/AIPI590_mechanistic_interpretability_wk7) · [Credits](../CREDITS.md) · [All investigations](../README.md)
