# Hybrid correction of reanalysis-based PV generation estimates – replication code

This repository contains the code for the working paper

> Scherer, K., Pflugfelder, Y. and Weber, C. (2026): *Hybrid correction of spatial and cohort-related
> bias in reanalysis-based photovoltaic generation estimates.* Working paper, House of Energy,
> Climate and Finance, University of Duisburg-Essen.

The code works in five steps:

1. Link the Marktstammdatenregister (MaStR) with EEG feed-in records into a plant-year panel of
   full-feed-in PV units in Germany: 770,038 units and 10,275,337 plant-years, 2007–2024.
2. Assign ERA5-Land and CAMS reanalysis data to the 400 NUTS-3 regions.
3. Simulate annual generation of every unit with a physical model chain.
4. Correct the model errors with a cohort-fixed-effects OLS model and a LightGBM model.
5. Evaluate both corrections on an installation-level held-out test sample, including spatial
   diagnostics.

## Repository structure

```
├── README.md
├── LICENSE                     licence of the code
├── CITATION.cff                citation metadata
├── environment.yml             conda environment (Python 3.12)
├── requirements.txt            pinned Python packages
├── run_all.py                  runs notebooks 01–08 in order
├── notebooks/
│   ├── config.py               all paths and settings
│   ├── 01_mastr_cleaning.ipynb
│   ├── 02_eeg_cleaning.ipynb
│   ├── 03_sample_and_panel.ipynb
│   ├── 04_weather_data.ipynb
│   ├── 05_physical_model.ipynb
│   ├── 06_hybrid_preparation.ipynb
│   ├── 07_hybrid_models.ipynb
│   └── 08_robustness.ipynb
├── data/
│   ├── README.md               sources, licences and expected file names
│   ├── raw/                    input data (not in the repository)
│   └── interim/                files passed between notebooks (created by the code)
└── results/
    ├── figures/                figures of the paper (created by the code)
    ├── tables/                 tables of the paper (created by the code)
    └── diagnostics/
```

## Pipeline

| Notebook | Content | Main output |
|---|---|---|
| `01_mastr_cleaning` | Cleaning and imputation of MaStR PV units, descriptives, selection of full-feed-in units with a single orientation | `pv_data_filtered.csv` |
| `02_eeg_cleaning` | Reading the EEG movement data 2023/2024 of the four TSOs, merge with MaStR, exclusion of sales forms 4/5, aggregation per unit, specific-yield (Tukey) filter | `eeg_all_2023_cleaned.csv`, `eeg_all_2024_cleaned.csv` |
| `03_sample_and_panel` | Exclusion of tracking/East–West units and of units with CF_EEG ≥ 0.30; MaStR → Anlagenschlüssel translator; linkage to the historical EEG panel 2007–2022 (Panel_OSF) | `eeg_wide_2007_2024.pkl` |
| `04_weather_data` | Download of ERA5-Land and CAMS EAC4 through the Copernicus APIs; NUTS-3 series; irradiance-weighted AOD, snow and wind indices | `base_table_ERA.pkl` |
| `05_physical_model` | Physical model chain 2007–2024 (Erbs, transposition, NOCT, DC, inverter, limitation, PR 0.85); CF evaluation; CF_EEG < 0.30 plausibility filter | `pv_panel_PMC_2007_2024.pkl` |
| `06_hybrid_preparation` | Analysis panel (ΔCF, age, weather indices), residual diagnostics | `hybrid_analysis_panel_2007_2024.pkl` |
| `07_hybrid_models` | Cohort-FE OLS, age × cohort interactions, specification without year FE, LightGBM, test-sample evaluation, maps, Moran's I, variance decomposition | tables and figures |
| `08_robustness` | Alternative cohort boundaries, commissioning-year diagnostic, OLS specification comparison | tables and figures |

Notebook 04 does not depend on notebooks 01–03 and can be run first, for example while the
downloads run in the background.

## Where to find the paper's results

| Paper | Notebook | File in `results/` |
|---|---|---|
| Figure 1 – coverage by year | 03 | `figures/fig01_coverage_by_year.png` (the paper's version was drawn in Excel from the same numbers) |
| Figure 2 – feed-in type, tariffs, prices | 01 | `figures/fig02_feed_in_type_tariffs.png` |
| Figure 3 – distribution of physical-model errors | 05 | `figures/fig03_physical_model_error_distribution.png` |
| Figure 4 – binned errors | 06 | `figures/fig04_binned_errors.png` |
| Figure 5 – errors by commissioning year | 06 | `figures/fig05_errors_by_commissioning_year.png` |
| Table 2 – cohort-FE OLS | 07 | `tables/table2_ols_cohort_fe_*.csv` |
| Figure 6 – LightGBM feature importance | 07 | `figures/fig06_lightgbm_feature_importance.png` |
| Table 3 – test-sample performance | 07 | `tables/table3_test_performance.csv` |
| Table 4 – spatial diagnostics | 07 | `tables/table4_morans_i_mae.csv`, `table4_morans_i_bias.csv`, `table4_variance_decomposition.csv` |
| Figure 7 – NUTS-3 MAE maps | 07 | `figures/fig07_nuts3_mae_maps.png` |
| Figure 8 – NUTS-3 bias maps | 07 | `figures/fig08_nuts3_bias_maps.png` |
| Figure 9 (App. A) | 06 | `figures/fig09_errors_by_commissioning_and_observation_year.png` |
| Table 5 (App. B) – OLS without year FE | 07 | `tables/table5_ols_no_year_fe_*.csv` |
| Table 6 (App. C) – cohort boundaries | 08 | `tables/table6_cohort_boundary_robustness.csv` |
| Table 7 (App. D) – age × cohort | 07 | `tables/table7_cohort_age_slopes.csv` (Wald tests printed in the notebook) |

Sample sizes quoted in the text (e.g. 736,403 / 719,144 units in 2023/2024; 7,703,984 training and
2,571,353 test observations) are printed in the notebooks.

## Requirements

* **Python 3.12** with the packages in `requirements.txt` (pandas 2.2; pandas 3 is not supported).
  These are the versions with which the results were reproduced.
* **Accounts** (free) at the Copernicus Climate Data Store and Atmosphere Data Store for the
  reanalysis downloads.
* **Hardware.** The analysis was run on an Apple M4 computer with 24 GB RAM. The data sets are large
  (4.8 million MaStR units, about 7 million EEG rows per year, 10.3 million plant-years).
* **Downloads.** The ERA5-Land download in notebook 04 can take several hours to days, depending on
  the queue at the Climate Data Store. Files that are already present are skipped, so an
  interrupted download can simply be resumed.

## How to run

1. **Get the code and create the environment**
   ```bash
   git clone https://github.com/KatjaScherer/pv-hybrid-correction.git
   cd pv-hybrid-correction
   conda env create -f environment.yml
   conda activate pv-hybrid
   ```
   (or `python -m venv .venv`, activate it, then `pip install -r requirements.txt`)

2. **Add the data** as described in [`data/README.md`](data/README.md):
   unpack the authors' data package (Zenodo, <https://doi.org/10.5281/zenodo.23687762>) into
   `data/raw/` and download `Panel_OSF.dta` from OSF.

3. **Set up the Copernicus credentials** (`~/.cdsapirc` and `~/.adsapirc`, see `data/README.md`) and
   accept the dataset licences on the CDS and ADS websites.

4. **Run the notebooks 01–08 in order**, either in JupyterLab (`jupyter lab`, open `notebooks/`) or
   all at once:
   ```bash
   python run_all.py
   ```
   `run_all.py` writes executed copies with all output to `results/executed_notebooks/` and leaves the
   notebooks in `notebooks/` unchanged.

Each notebook prints lines such as
`[check] pv_data_filtered_rows: 921,917  (matches original run)`
that compare key sample sizes with the original analysis.

## Reproducibility

* **Random seeds.** The train/test split and the internal LightGBM validation split use
  `GroupShuffleSplit(random_state=42)`, and LightGBM uses seed 42. The `User_type` imputation uses
  `random_state=42`. The Moran's I permutation tests are seeded in notebook 07.
* **Software versions.** `requirements.txt` lists the versions with which the results were
  reproduced. With other versions, or a different number of CPU threads, LightGBM results (and the
  LightGBM-based `User_type` imputation in notebook 01) can differ marginally.
* **Data vintage.** MaStR and the EEG movement data are updated by their publishers. Use the data
  package to reproduce the paper exactly.
* **Verification.** Run on the input data of the data package, the notebooks reproduce all
  results reported in the paper exactly.

## Implementation notes

1. **Negative Strommenge.** In notebook 02, all rows with Strommenge ≤ 0 are dropped before the
   annual quantities are summed per unit. For units with correction bookings (for example −868 /
   +868 / +7,298 kWh, a re-booking at a corrected tariff), the reversal is dropped and the re-booking
   kept. The unit is then assigned 8,166 kWh instead of the net 7,298 kWh. About 3.6 % of units have
   at least one negative row; the specific-yield (Tukey) and CF filters remove part of the affected
   cases.
2. **Timing of irradiance.** After de-accumulation, the SSRD value at time t is the mean irradiance
   over the preceding hour (t−1h, t]. Solar position, decomposition and transposition are evaluated
   at t, the end of the interval. A common convention is to evaluate solar geometry at the interval
   midpoint (t − 30 min). The current timing shifts the geometry by half an hour, which affects
   east- and west-facing units differently.

## Licence

The code is released under the MIT licence (see [`LICENSE`](LICENSE)). The input data are not part
of this licence; the licences and terms of use of the data providers apply (see `data/README.md`).

## Citation

If you use this code, please cite the paper above. Citation metadata for the code are in
[`CITATION.cff`](CITATION.cff).

## Contact

Katja Scherer, House of Energy, Climate and Finance, University of Duisburg-Essen –
katja.scherer@tu-dortmund.de
