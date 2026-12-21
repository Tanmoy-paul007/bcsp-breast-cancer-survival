# Breast Cancer Survival Prediction with a Clinically Anchored XGBoost-Cox Model (AXC)

Code for the study **"Breast Cancer Survival Prediction using Machine Learning and Explainable AI: A Clinically Anchored, Pathway-Level Model with Multi-Cohort External Validation"**.

**Author:** Tanmoy Paul · **Supervisor:** Dr. Mohammad Azam Khan
Daffodil International University, Dhaka, Bangladesh

---

## What this repository contains

| File | Content |
|---|---|
| `BCSP-NB01-data-audit.ipynb` … `BCSP-NB08-explainability.ipynb` | The eight Jupyter notebooks that download the public data and produce every table and figure of the paper |
| `prereg.yaml` | The pre-registration: hypotheses H1–H5, models, tuning grids, seeds and metrics, fixed before any model was fitted |
| `SHA256SUMS.txt` | SHA-256 of `prereg.yaml` (`913eade9…f942`), as reported in the paper |
| `requirements.txt` | Python package versions used on Kaggle |
| `check_notebooks.py` | Removes cell outputs and checks the notebooks for patient identifiers before upload |
| `CITATION.cff`, `LICENSE` | How to cite this code; MIT License |

**No patient-level data, trained models or data files are stored here.** All data are public and are downloaded by the notebooks themselves.

## The model in one paragraph

AXC (Anchored XGBoost-Cox) predicts overall survival. A Cox model on routine clinical variables (R0: age, T stage, node status, ER, PR, HER2, PAM50 subtype) gives each patient a clinical log hazard. This value is passed to XGBoost (`survival:cox`) as a fixed **base margin** (the anchor), so the trees learn only a **genomic correction** from 50 MSigDB Hallmark pathway scores:

```
log hazard = R0 clinical linear predictor + sum of trees on 50 pathway scores
```

With zero trees AXC equals R0. Each patient's risk splits exactly into a clinical part and a genomic part, and the genomic part is explained per pathway with TreeSHAP.

In the code, `prereg.yaml` and the output file names, AXC keeps its internal identifier **STAR** (for example `star_metrics_by_fold.csv`), because these files are sealed by SHA-256.

## Data (all public)

| Cohort | Role | Platform | Patients | Deaths | Source |
|---|---|---|---|---|---|
| TCGA-BRCA | Development | RNA-seq | 1,057 | 150 | cBioPortal (PanCancer Atlas) |
| METABRIC | External (primary test) | Illumina microarray | 1,979 | 1,143 | cBioPortal |
| SCAN-B (GSE96058) | External | RNA-seq | 3,273 | 336 | NCBI GEO |
| GSE20685 | External | Affymetrix U133 Plus 2.0 | 327 | 83 | NCBI GEO |

Hallmark gene sets: MSigDB Hallmark (50 sets). Endpoint: overall survival.

## Notebooks

| Notebook file | Purpose |
|---|---|
| `BCSP-NB01-data-audit.ipynb` | Downloads the four cohorts, harmonises clinical and survival data, patient flow |
| `BCSP-NB02-features.ipynb` | Within-patient rank pathway scores, clinical features, CV folds; writes and seals `prereg.yaml` |
| `BCSP-NB03-baselines.ipynb` | R0 (clinical Cox) and M1–M4 (CoxNet, random survival forest, gradient-boosted trees, XGBoost-Cox) under 5 × 5 nested CV |
| `BCSP-NB04-anchored-model.ipynb` | AXC under the same nested CV; hypothesis H2 |
| `BCSP-NB05-ablations.ipynb` | A1–A5; hypothesis H3 |
| `BCSP-NB06-calibration.ipynb` | Calibration slope, O/E, decision curves, risk groups |
| `BCSP-NB07-external-validation.ipynb` | Refits all models on TCGA-BRCA, seals them with SHA-256, then tests once on METABRIC, SCAN-B and GSE20685; hypotheses H1 and H4 |
| `BCSP-NB08-explainability.ipynb` | TreeSHAP, permutation and drop-column importance against a null; hypothesis H5 |

## How to run (Kaggle)

1. Upload or import each notebook to Kaggle.
2. Settings: **Internet on**, **Accelerator: None (CPU)**.
3. Run the notebooks **in order, NB01 → NB08**. From NB02 on, attach the outputs of the earlier notebooks with **Add Input → Your Work → Notebooks**; the first cell of each notebook lists the inputs it needs.
4. Each notebook writes aggregate results to `outputs/share/` and patient-level files to `outputs/private/`. Only `outputs/share/` is meant to be shared.

Runtimes on a 4-core Kaggle CPU (25 Nov 2026): NB04 9.7 min, NB05 171.1 min, NB06 0.5 min, NB07 34.4 min, NB08 2.2 min.

## Main results

| Analysis | R0 (clinical) | AXC |
|---|---|---|
| TCGA-BRCA, internal 5 × 5 CV, Harrell's C | 0.712 | 0.711 |
| METABRIC, C difference vs R0 (95% CI) | — | −0.005 (−0.012 to 0.002) |
| SCAN-B, C difference vs R0 (95% CI) | — | +0.026 (0.010 to 0.043) |
| GSE20685 (reduced clinical set), C difference vs R0 | — | +0.018 |
| Calibration slope, SCAN-B / GSE20685 | — | 1.05 / 0.98 |

Pre-registered hypotheses: H1–H3 not met; H4 and H5 met (four pathways shared by the three explainers at K = 10 against a null of two, P = 0.0002).

## Software

Python 3.13; numpy 2.1.3, pandas 2.3.3, scipy 1.16.3, scikit-learn 1.9.1, scikit-survival 0.28.0, lifelines 0.30.3, xgboost 3.4.1 (see `requirements.txt`).

## Citation

If you use this code, please cite the paper (reference to be added on publication) and this repository (see `CITATION.cff`).

## License

Code: MIT License (see `LICENSE`). The data belong to their original providers and are used under their terms.
