# Data

No data files are stored in this Git repository: the files are too large for GitHub (100 MB limit
per file), and they remain subject to the licences of their providers. The folder layout below is
where the notebooks expect the files. All paths are defined in `notebooks/config.py`.

There are three groups of input data:

* **Provided by the authors** in a separate data package on Zenodo:
  <https://doi.org/10.5281/zenodo.23687762>.
  Unpack it into `data/raw/` so that the files end up in the sub-folders listed below.
* **To be downloaded by the user** from OSF: the historical EEG panel `Panel_OSF.dta`.
* **Downloaded automatically** by notebook `04_weather_data.ipynb` through the Copernicus APIs
  (ERA5-Land and CAMS EAC4); this needs free accounts (see below).

`data/interim/` is filled by the notebooks (intermediate files passed from one notebook to the next).

## Overview

| File(s) | Folder | Used in | Obtained from | Availability |
|---|---|---|---|---|
| `MaStR_data.csv` | `raw/mastr/` | 01 | Marktstammdatenregister | provided |
| `NUTS_2021.csv` | `raw/nuts/` | 01 | Eurostat, postal codes → NUTS-3 (NUTS 2021) | provided |
| `NUTS_RG_20M_2021_4326.*` (shp, shx, dbf, prj, cpg) | `raw/nuts/` | 01, 02, 04, 07 | Eurostat GISCO | provided |
| `EEG_Volleinspeisung_10kW_monthly_2000_2025.xlsx` | `raw/tariffs/` | 01 | compiled by the authors (BNetzA, BDEW) | provided |
| EEG movement data 2023 and 2024 (see list below) | `raw/eeg/` | 02 | netztransparenz.de | provided |
| `Panel_OSF.dta` | `raw/osf/` | 03 | OSF project y4gvb | **download** |
| `base_table_regions.csv` | `raw/regions/` | 04 | NUTS-3 centroids, computed at the authors' chair | provided |
| ERA5-Land monthly NetCDF files | `raw/weather/era5land_monthly/` | 04 | Copernicus CDS | **API (notebook 04)** |
| CAMS EAC4 AOD NetCDF files | `raw/weather/cams_eac4_yearly/` | 04 | Copernicus ADS | **API (notebook 04)** |

## Details

### MaStR – `raw/mastr/MaStR_data.csv`
Marktstammdatenregister of the Bundesnetzagentur, <https://www.marktstammdatenregister.de>.
Download via the online portal as of 1 July 2025, filters "Land" = 84 (Germany) and
"Betriebsstatus" = 35 ("in Betrieb"); PV units (Stromerzeugungseinheiten Solar).
Licence: Datenlizenz Deutschland – Namensnennung – Version 2.0 (dl-de/by-2-0).

### NUTS tables – `raw/nuts/`
* `NUTS_RG_20M_2021_4326.shp` (+ `.shx`, `.dbf`, `.prj`, `.cpg`): NUTS 2021 regions, scale 1:20 million,
  EPSG:4326, from Eurostat GISCO,
  <https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units/territorial-units-statistics>.
  The GISCO terms of use apply (non-commercial use); attribution: © EuroGeographics for the
  administrative boundaries.
* `NUTS_2021.csv`: correspondence table German postal codes → NUTS-3 (NUTS 2021 version) from
  Eurostat ("Postcodes and NUTS", accessible via the TERCET service linked on
  <https://ec.europa.eu/eurostat/web/nuts/correspondence-tables>). Semicolon-separated, columns
  `NUTS3` and `CODE` (values in single quotes). The file name of the original download was not
  recorded. Eurostat updates these tables to newer NUTS versions, so use the file from the data package.

### EEG tariffs and household electricity prices – `raw/tariffs/`
`EEG_Volleinspeisung_10kW_monthly_2000_2025.xlsx`: monthly EEG feed-in tariff for full-feed-in
PV units ≤ 10 kW and household electricity prices, compiled by the authors from the Bundesnetzagentur
tariff archive
(<https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/ErneuerbareEnergien/EEG_Foerderung/Archiv_VergSaetze/start.html>)
and BDEW. Columns used: `Date`, `Year`, `Month`, `EEG_full_feed_in_<=10kW_ct_per_kWh`,
`Household_price_ct_per_kWh_dot_July_only`. Used only for Figure 2.

### EEG movement data (EEG-Bewegungsdaten) 2023 and 2024 – `raw/eeg/`
Annual EEG settlement data of the four transmission system operators,
<https://www.netztransparenz.de/de-de/Erneuerbare-Energien-und-Umlagen/EEG/EEG-Abrechnungen/EEG-Jahresabrechnungen/EEG-Bewegungsdaten>.
The files are included in the data package with the permission of the four transmission system
operators; non-commercial and commercial use is permitted with the source attribution
"Quelle: netztransparenz.de – 50Hertz Transmission GmbH, Amprion GmbH, TenneT TSO GmbH, TransnetBW GmbH".

Expected file names (the TSOs publish different formats; notebook 02 handles each one):

```
raw/eeg/
├── EEG_50Hertz_2023_1.csv
├── EEG_50Hertz_2023_2.csv
├── EEG_50Hertz_2024_1.csv
├── EEG_50Hertz_2024_2.csv
├── EEG_Transnet_2023_1.csv
├── EEG_Transnet_2023_2.csv
├── EEG_Transnet_2024_1.csv
├── EEG_Transnet_2024_2.csv
├── EEG_TenneT_2023.txt
├── EEG_TenneT_2024_1.csv
├── EEG_TenneT_2024_2.csv
├── EEG_TenneT_2024_3.csv
├── EEG_amprion_2023/        # all *.csv files of Amprion 2023 (14 files, Bewegungsdaten_*.csv)
└── EEG_amprion_2024/        # all *.csv files of Amprion 2024 (14 files)
```

### Historical EEG panel 2007–2022 – `raw/osf/Panel_OSF.dta` (download)
Annual EEG generation per unit 2007–2021 from Batz Lineiro & Müsgens
(<https://doi.org/10.1016/j.enpol.2021.112618>, <https://doi.org/10.1016/j.enpol.2022.113317>),
extended to 2022 by Prieto Melo et al. (<https://doi.org/10.1016/j.eneco.2026.109282>).
Download from <https://osf.io/y4gvb/files/osfstorage>: the file `Panel_OSF.dta` is contained in the
zip folder `2PaymentRegister`. Place it at `data/raw/osf/Panel_OSF.dta`. Licence: see the OSF project page.

### NUTS-3 centroids – `raw/regions/base_table_regions.csv`
One row per German NUTS-3 region (semicolon-separated). Columns used: `nutsID`, `latPoint`, `lonPoint`
(centroid coordinates used to pick the nearest reanalysis grid node). The centroids were computed
at the House of Energy, Climate and Finance, University of Duisburg-Essen.

### ERA5-Land – `raw/weather/era5land_monthly/` (API)
ERA5-Land hourly data (Muñoz Sabater, J., 2019: ERA5-Land hourly data from 1950 to present.
Copernicus Climate Change Service (C3S) Climate Data Store (CDS), DOI: 10.24381/cds.e2161bac;
reference publication: Muñoz-Sabater et al., 2021, *Earth Syst. Sci. Data* 13, 4349–4383).
Variables: `surface_solar_radiation_downwards`, `2m_temperature`, `snow_depth`,
`10m_u_component_of_wind`, `10m_v_component_of_wind`; 2007–2024; area 56°N, 5°E, 46°N, 16°E.
One file per variable and month, named `era5land_<var>_hourly_DE_<year>_<month>.nc`
(5 × 216 files, about 12 GB).

If you already have one complete file per variable for 2007–2024 (for example merged from the
monthly files with `xr.open_mfdataset(..., combine="by_coords").to_netcdf(...)`), place it at
`raw/weather/era5land_<var>_hourly_DE_2007_2024.nc`. Notebook 04 then uses it and skips the
monthly downloads of that variable.

Licence: please check the licence shown on the CDS dataset page and accept it there before the first
download (it is required for API access).

### CAMS EAC4 aerosol optical depth – `raw/weather/cams_eac4_yearly/` (API)
CAMS global reanalysis (EAC4), variable `total_aerosol_optical_depth_550nm`, 3-hourly, 0.75°,
2007–2024, same area; Copernicus Atmosphere Data Store (ADS). Reference publication:
Inness, A. et al. (2019): The CAMS reanalysis of atmospheric composition. *Atmos. Chem. Phys.* 19,
3515–3556, <https://doi.org/10.5194/acp-19-3515-2019>. Please take the dataset citation and licence from
the ADS dataset page and accept the licence there before the first download.

The yearly files (`cams_eac4_aod550_<year>.nc`) are merged into `raw/weather/CAMS_EAC4_aod550_2007_2024.nc`.
If you already have a complete AOD file for 2007–2024 (variable `aod550`, dimensions
`valid_time`, `latitude`, `longitude`), you can place it under that name; the download is then skipped.

## Credentials for the Copernicus APIs

Credentials are read from files in your home directory and are never part of this repository.

`~/.cdsapirc` (Climate Data Store, ERA5-Land):
```
url: https://cds.climate.copernicus.eu/api
key: <your CDS personal access token>
```

`~/.adsapirc` (Atmosphere Data Store, CAMS):
```
url: https://ads.atmosphere.copernicus.eu/api
key: <your ADS personal access token>
```

Alternatively, set the environment variables `CDSAPI_URL`/`CDSAPI_KEY` and `ADSAPI_URL`/`ADSAPI_KEY`.
The tokens are shown on your profile page after logging in to the respective data store.
The exact request syntax can be compared with the "Show API request" option on each dataset's download page.
