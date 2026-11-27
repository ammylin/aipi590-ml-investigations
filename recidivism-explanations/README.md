# Explaining a classroom recidivism prediction

My ML Court work uses SHAP and LIME to explain the same Random Forest prediction for a supplied case. The notebook retains the other course cases; [COURSE_NOTES.md](COURSE_NOTES.md) contains my original written analysis.

[Read the notebook](machine_learning_court.ipynb) · [Open in Colab](https://colab.research.google.com/github/ammylin/aipi590-ml-investigations/blob/main/recidivism-explanations/machine_learning_court.ipynb)

## Setup

From the repository root:

```sh
cd recidivism-explanations
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt jupyterlab
python -m jupyter lab
```

On Windows, activate with `.venv\Scripts\Activate.ps1` in PowerShell.

Use Python 3.12. The full notebook downloads the Adult dataset from OpenML and the COMPAS dataset from ProPublica, and uses scikit-learn's bundled breast-cancer data for another supplied case. To focus on my contribution, start at Case 3, run its data/model cell and focus-instance cell, then run the SHAP/LIME explanation cell and read the interpretation. The explanation setup is self-contained in that cell. Explanations describe model behavior and do not establish fairness or causal effects.

## Sources

[Imported source](https://github.com/ammylin/aipi590-ml-investigations/tree/c4981ffd10e5bb67ec52e4a25fdcbfedcfe08fa4) · [Credits](../CREDITS.md) · [All investigations](../README.md)
