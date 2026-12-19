
# Week 1 - Heat Equation Mathematical Foundation

## 1. Introduction
The heat equation is a mathematical model used to describe how temperature changes over time and across a physical domain.

In the AeroTwin project, we are exploring Physics-Informed Neural Networks (PINNs) to understand heat transfer behaviour.

## 2. Governing Heat Equation

The one-dimensional transient heat equation is:

rho * Cp * (dT/dt) = k * (d2T/dx2) + Q

Where:
- rho = Material density
- Cp = Specific heat capacity
- T = Temperature
- t = Time
- x = Spatial coordinate
- k = Thermal conductivity
- Q = Internal heat generation

## 3. PINN Approach

A Physics-Informed Neural Network learns the temperature distribution while satisfying the governing heat equation.

The network takes spatial position (x) and time (t) as inputs and predicts temperature (T).

## 4. Physics Loss

The physics loss measures how closely the neural network prediction satisfies the heat equation.

It is calculated using the residual of the governing equation.

## 5. Initial and Boundary Conditions

Initial conditions specify the temperature distribution at the beginning of the simulation.

Boundary conditions specify the temperature or heat behaviour at the boundaries of the domain.

## 6. Current Progress

- Studied the mathematical formulation of the heat equation.
- Identified the physical parameters involved.
- Understood how PINNs incorporate governing equations.
- Started preparing the mathematical foundation for implementation.

## 7. Future Work

- Confirm the actual aerospace application with the mentor.
- Identify suitable turbine geometry and material properties.
- Implement and validate the PINN model.

Note: This is a preliminary mathematical study, not yet a validated turbine-specific thermal model.


## Simulation Results – 19 December 2026

The preliminary PINN heat equation model was executed successfully using Python and PyTorch on the CPU.

The model predicts the temperature distribution along a one-dimensional domain at time t = 0.2. The predicted temperature profile is compared with the analytical reference solution.

The simulation graph is saved as `outputs/pinn_heat_prediction.png`.

This experiment provides an initial understanding of physics-informed neural networks and their application to thermal modelling. The current model is a simplified prototype and requires further validation using actual turbine geometry and thermal parameters.
