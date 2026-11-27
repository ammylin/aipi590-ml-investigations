# Adversarial image patches

An ImageNet-pretrained ResNet-34 is used to study targeted adversarial patches. The notebook includes the supplied tutorial and custom bear and guitar patch experiments. Read the original attribution in the opening cell and the custom sections near the end.

[Read the notebook](adversarial-ai-example-notebooks/adversarial_attacks_patches.ipynb) · [Open in Colab](https://colab.research.google.com/github/ammylin/aipi590-ml-investigations/blob/main/adversarial-patches/adversarial-ai-example-notebooks/adversarial_attacks_patches.ipynb)

## Setup

From the repository root:

```sh
cd adversarial-patches
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt jupyterlab
python -m jupyter lab
```

On Windows, activate with `.venv\Scripts\Activate.ps1` in PowerShell.

Use Python 3.12 and a GPU runtime for the training sections when available. The notebook downloads tutorial image data, pretrained patches, and model weights. Run Jupyter from this module folder. Local image paths resolve within the module; downloaded data, checkpoints, and newly generated patch images go under `generated/`. The checked-in image artifacts remain unchanged. In Colab, first clone the collection with `!git clone https://github.com/ammylin/aipi590-ml-investigations.git` if it is not already present; the notebook locates its module in the clone.

## Sources

[Imported source](https://github.com/ammylin/aipi590-ml-investigations/tree/b5ba9cdda249eafc603be0a7cd0ec8820c0d092f) · [Credits](../CREDITS.md) · [All investigations](../README.md)
