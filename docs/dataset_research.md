# AeroTwin – Dataset Research

## 1. Introduction
AeroTwin aims to develop a Physics-Informed Neural Network (PINN) for predicting thermal behaviour in aerospace turbine blades.

Dataset research is required to identify suitable experimental data for model training and validation.

## 2. Dataset Sources Investigated

### NASA Film Cooling Dataset
- Source: NASA
- Contains experimental measurements related to film cooling.
- Includes temperature, velocity and heat-transfer-related measurements.
- Potential use: Thermal behaviour analysis and PINN validation.

### NASA Turbine Geometry and Grid Dataset
- Source: NASA
- Provides turbine-related geometry, computational grids and boundary-condition information.
- Potential use: Future geometry and simulation integration.

### SPLEEN High-Speed Turbine Cascade Dataset
- Contains experimental turbine cascade measurements.
- Includes pressure, temperature and flow-related parameters.
- Potential use: Reference data for turbine flow and thermal analysis.

## 3. Dataset Selection Considerations
The final dataset will be selected based on:
- Availability of temperature measurements.
- Availability of spatial coordinates.
- Data quality and units.
- Compatibility with the governing physical equations.
- Suitability for PINN training and validation.

## 4. Planned Implementation
1. Download and inspect the selected dataset.
2. Identify variables, coordinate systems and units.
3. Clean and preprocess the experimental data.
4. Prepare training and validation samples.
5. Integrate the data into the PINN model.
6. Evaluate predictions using suitable error metrics.

## 5. Current Status
Dataset research is in progress. Final dataset selection and integration will follow mentor clarification and data inspection.