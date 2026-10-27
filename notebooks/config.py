"""
Central configuration for the replication code.

All notebooks import this module (``import config as cfg``). It defines

* the folder layout (raw inputs, intermediate files, results),
* the file names of every input and intermediate dataset,
* the reanalysis download settings, and
* small helpers to save tables/figures and to compare key sample sizes
  with the values obtained in the authors' original run.

Nothing in here changes any computation; it only replaces the hard-coded
file names of the original notebooks.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Folder layout
# ---------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]

DATA = ROOT / "data"
RAW = DATA / "raw"            # inputs: provided by the authors or downloaded
INTERIM = DATA / "interim"    # files written by one notebook and read by the next

RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"
TABLES = RESULTS / "tables"
DIAGNOSTICS = RESULTS / "diagnostics"

# ---------------------------------------------------------------------------
# Raw inputs (see data/README.md for sources and licences)
# ---------------------------------------------------------------------------

# 01: MaStR and auxiliary tables
MASTR_CSV = RAW / "mastr" / "MaStR_data.csv"
NUTS_PLZ_CSV = RAW / "nuts" / "NUTS_2021.csv"
NUTS_SHP = RAW / "nuts" / "NUTS_RG_20M_2021_4326.shp"
TARIFF_XLSX = RAW / "tariffs" / "EEG_Volleinspeisung_10kW_monthly_2000_2025.xlsx"

# 02: EEG movement data (Bewegungsdaten) 2023 and 2024 of the four TSOs
EEG_DIR = RAW / "eeg"

# 03: historical EEG panel 2007-2022 (OSF, to be downloaded by the user)
PANEL_OSF_DTA = RAW / "osf" / "Panel_OSF.dta"

# 04: NUTS-3 centroids and reanalysis data
REGIONS_CSV = RAW / "regions" / "base_table_regions.csv"
WEATHER_DIR = RAW / "weather"
ERA5LAND_MONTHLY_DIR = WEATHER_DIR / "era5land_monthly"
CAMS_YEARLY_DIR = WEATHER_DIR / "cams_eac4_yearly"
# Optional: a complete, pre-downloaded CAMS EAC4 AOD file (2007-2024).
# If this file exists, it is used instead of the yearly API downloads.
CAMS_AOD_FILE = WEATHER_DIR / "CAMS_EAC4_aod550_2007_2024.nc"

# ---------------------------------------------------------------------------
# Intermediate files (written by the notebooks)
# ---------------------------------------------------------------------------

PV_DATA_FILTERED = INTERIM / "pv_data_filtered.csv"                 # 01 -> 02
EEG_2023_CLEANED = INTERIM / "eeg_all_2023_cleaned.csv"             # 02 -> 03
EEG_2024_CLEANED = INTERIM / "eeg_all_2024_cleaned.csv"             # 02 -> 03
EEG_2023_SAMPLE_PKL = INTERIM / "eeg_all_2023_sample.pkl"           # 03 (filtered 2023 units)
EEG_2024_SAMPLE_PKL = INTERIM / "eeg_all_2024_sample.pkl"           # 03 (filtered 2024 units)
TRANSLATOR_CSV = INTERIM / "mastr_to_anlagenschluessel.csv"         # 03
EEG_WIDE_PKL = INTERIM / "eeg_wide_2007_2024.pkl"                   # 03 -> 05
BASE_TABLE_ERA_PKL = INTERIM / "base_table_ERA.pkl"                 # 04 -> 05
PM_CHECKPOINT_PKL = INTERIM / "pv_wide_physical_model_checkpoint.pkl"
BASE_TABLE_PMC_PKL = INTERIM / "base_table_PMC_2007_2024.pkl"       # 05 -> 06
PV_WIDE_PMC_PKL = INTERIM / "pv_wide_PMC_2007_2024.pkl"             # 05 -> 06
PV_PANEL_PMC_PKL = INTERIM / "pv_panel_PMC_2007_2024.pkl"           # 05 -> 06
HYBRID_PANEL_PKL = INTERIM / "hybrid_analysis_panel_2007_2024.pkl"  # 06 -> 07, 08

# ---------------------------------------------------------------------------
# Reanalysis download settings (04_weather_data)
# ---------------------------------------------------------------------------

YEARS = range(2007, 2025)
AREA = [56, 5, 46, 16]   # North, West, South, East (degrees)

ERA5LAND_VARIABLES = {
    # short name used in file names : CDS variable name
    "w10mu": "10m_u_component_of_wind",
    "w10mv": "10m_v_component_of_wind",
    "ssrd": "surface_solar_radiation_downwards",
    "t2m": "2m_temperature",
    "sd": "snow_depth",
}
# Optional: one complete file per ERA5-Land variable (2007-2024), e.g. merged from the monthly
# files. If present, notebook 04 uses it and does not download the monthly files of that variable.
ERA5LAND_MERGED_FILES = {short: WEATHER_DIR / f"era5land_{short}_hourly_DE_2007_2024.nc"
                         for short in ERA5LAND_VARIABLES}

CDS_DATASET_ERA5LAND = "reanalysis-era5-land"
ADS_DATASET_CAMS = "cams-global-reanalysis-eac4"
ADS_VARIABLE_AOD = "total_aerosol_optical_depth_550nm"
ADS_URL_DEFAULT = "https://ads.atmosphere.copernicus.eu/api"
ADS_RC_FILE = Path.home() / ".adsapirc"

# ---------------------------------------------------------------------------
# Sample sizes of the authors' original run (used only for printed checks)
# ---------------------------------------------------------------------------

EXPECTED = {
    "mastr_raw_rows": 4_779_046,
    "mastr_after_commissioning_2000": 4_770_412,
    "mastr_after_plug_and_play": 4_767_803,
    "pv_data_filtered_rows": 921_917,
    "eeg_2023_combined_rows": 7_096_813,
    "eeg_2024_combined_rows": 7_419_762,
    "eeg_2023_cleaned_units": 755_276,
    "eeg_2024_cleaned_units": 738_128,
    "eeg_2023_after_special_cases": 742_886,
    "eeg_2024_after_special_cases": 724_825,
    "eeg_2023_sample_units": 736_899,
    "eeg_2024_sample_units": 719_676,
    "translator_rows": 764_716,
    "wide_panel_units": 770_070,
    "pm_plant_years_before_cf_filter": 10_298_808,
    "pm_plant_years_after_cf_filter": 10_275_337,
    "hybrid_units": 770_038,
    "hybrid_train_obs": 7_703_984,
    "hybrid_test_obs": 2_571_353,
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def ensure_dirs():
    """Create all output folders (no effect if they already exist)."""
    for d in (INTERIM, FIGURES, TABLES, DIAGNOSTICS,
              ERA5LAND_MONTHLY_DIR, CAMS_YEARLY_DIR):
        d.mkdir(parents=True, exist_ok=True)


def check(key, observed):
    """Print whether a sample size matches the authors' original run.

    This never stops the notebook; it only makes deviations visible
    (e.g. if a newer MaStR or EEG download is used).
    """
    expected = EXPECTED[key]
    if int(observed) == expected:
        print(f"[check] {key}: {int(observed):,}  (matches original run)")
    else:
        print(f"[check] {key}: {int(observed):,}  "
              f"(original run: {expected:,}; difference {int(observed) - expected:+,})")


def save_table(df, name, index=False):
    """Write a result table to results/tables/<name>.csv."""
    TABLES.mkdir(parents=True, exist_ok=True)
    path = TABLES / f"{name}.csv"
    df.to_csv(path, index=index)
    print(f"Saved table: {path.relative_to(ROOT)}")
    return path


def save_figure(fig, name, dpi=300):
    """Write a figure to results/figures/<name>.png."""
    FIGURES.mkdir(parents=True, exist_ok=True)
    path = FIGURES / f"{name}.png"
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    print(f"Saved figure: {path.relative_to(ROOT)}")
    return path
