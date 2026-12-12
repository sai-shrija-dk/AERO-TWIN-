
# AeroTwin – PINN Research Notes

## 1. Introduction
Physics-Informed Neural Networks (PINNs) are neural networks that combine machine learning with mathematical equations representing physical laws.

They are used to solve scientific and engineering problems by incorporating physical constraints into the model training process.

## 2. Working Principle
PINNs work by:
1. Taking physical variables as input.
2. Passing the inputs through a neural network.
3. Predicting physical quantities.
4. Calculating data loss.
5. Calculating physics-based loss.
6. Combining the losses.
7. Updating network parameters to minimize the total loss.

## 3. Main Components
- Neural Network
- Input and output variables
- Governing physical equations
- Initial and boundary conditions
- Physics-based loss function
- Optimization algorithm

## 4. PINN Loss Function

L_total = L_data + λp * L_physics + λb * L_boundary

Where:
- L_data represents data prediction error.
- L_physics represents physical equation residual.
- L_boundary represents boundary condition error.
- λp and λb represent weighting parameters.

## 5. Aerospace Applications
- Aerodynamics
- Structural mechanics
- Propulsion systems
- Flight dynamics
- Thermal analysis

## 6. Advantages
- Incorporates physical laws into machine learning.
- Can learn from limited measurement data when physics is known.
- Supports forward and inverse problems.
- Encourages physically consistent predictions.

## 7. Challenges
- Computationally expensive training.
- Difficulty handling complex physical systems.
- Sensitivity to loss weighting.
- Convergence difficulties.
- Challenges with high-dimensional problems.

## 8. Research Reference
Raissi, M., Perdikaris, P., and Karniadakis, G. E. (2019).

Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations.

Journal of Computational Physics, Volume 378, Pages 686–707.

DOI: 10.1016/j.jcp.2018.10.045

## 9. Pending Investigation
- Confirm the exact aerospace application.
- Identify governing equations.
- Identify model inputs and outputs.
- Select a suitable dataset.
- Define model evaluation metrics.
