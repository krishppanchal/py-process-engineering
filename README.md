# py-process-engineering

python for chemical process work, in two parts:

- **lab → process models:** data i collected in UT Austin labs, modeled from first principles and scaled up to the industrial process it represents (oil & gas / refining)
- **manufacturing quality analytics:** batch data analysis the way a plant process engineer would do it (rework, right first time, root cause, SPC)


## lab → process models

| project | what it covers | industrial link | status |
|---|---|---|---|
| [distillation + gc](separations/distillation) | simple distillation of acetone/toluene, gc composition analysis, raoult's law t-x-y model, rayleigh equation | crude oil fractionation | ✅ complete |
| [extraction + recrystallization](separations/purification) | mass balance across a two-step purification process, actual vs. theoretical recovery | solvent extraction, crystallization | 🔜 in progress |
| column chromatography | adsorptive separation | molecular sieves, adsorption units | 🔜 planned |

## manufacturing quality analytics

| project | what it covers | status |
|---|---|---|
| [batch quality analysis](batch-analysis/) | cleaned a messy batch export and found what drives rework: a bad product formula, a bad raw material lot, and a production line running high viscosity. separated raw material vs. formula effects. *simulated data* | 🔜 in progress |

## tools
python · numpy · pandas · scipy · matplotlib · jupyter

## run it
pip install -r requirements.txt, then open any project's analysis.ipynb

---
© 2026 krish panchal. all rights reserved.