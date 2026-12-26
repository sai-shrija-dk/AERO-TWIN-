
# AeroTwin - NASA IR Dataset Analysis

## 1. Dataset Overview

The NASA Film Cooling IR dataset contains experimental surface temperature and film-cooling effectiveness measurements obtained using infrared imaging techniques.

The experiment uses a flat plate with three cooled inclined jets interacting with a crossflow.

## 2. Dataset Files

The dataset contains:

- Excel workbook containing surface temperatures and span-averaged film-cooling effectiveness.
- ASCII DAT files containing film-cooling effectiveness contour data.
- Tecplot LPK layout files for contour visualization.
- README documentation describing the experimental measurements.

## 3. Identified Variables

| Variable | Description |
|---|---|
| T_IR | Infrared surface temperature |
| eta_IR | Infrared film-cooling effectiveness |

## 4. Initial Data Inspection

The Excel worksheet was inspected.

Example observed values:

| T_IR | eta_IR |
|---|---|
| 72.2 | 0.0579 |
| 71.8 | 0.0759 |
| 72.3 | 0.0534 |
| 72.4 | 0.0489 |

The temperature units and complete measurement format require further verification.

## 5. Planned Data Processing

1. Export experimental measurements into CSV format.
2. Inspect all worksheet columns and available spatial information.
3. Check missing and invalid values.
4. Validate data units and measurement ranges.
5. Prepare suitable data for PINN integration.

## 6. Project Relevance

The experimental measurements will be investigated as reference data for AeroTwin thermal modelling.

The dataset represents a flat-plate film-cooling experiment and is not a complete turbine-blade geometry dataset.

## 7. Current Status

NASA IR dataset downloaded and extracted.

README and initial Excel measurements inspected.

Further data preprocessing and spatial-coordinate verification are pending.
