
# AeroTwin - PINN Model Architecture

## 1. Introduction

Physics-Informed Neural Networks (PINNs) combine
deep learning with mathematical physics equations.
They are used to approximate solutions to physical
systems governed by differential equations.

## 2. Model Architecture

The AeroTwin initial prototype uses a fully
connected neural network developed using PyTorch.

- Input features: Spatial position (x) and time (t)
- Hidden layers: 3
- Neurons per hidden layer: 64
- Activation function: Tanh
- Output: Predicted temperature

## 3. Governing Equation

The one-dimensional transient heat equation is:

du/dt = alpha * d2u/dx2

Where:
- u represents normalized temperature.
- alpha represents thermal diffusivity.
- x represents spatial position.
- t represents time.

## 4. Loss Function

The total loss consists of:

1. Physics loss
2. Initial condition loss
3. Boundary condition loss

The model minimizes these losses during training.

## 5. Development Tools

- Python
- PyTorch
- NumPy
- Matplotlib
- Visual Studio Code
- GitHub

## 6. Current Limitations

- Uses a simplified one-dimensional heat equation.
- Uses illustrative thermal parameters.
- Does not yet include actual turbine geometry.
- Requires validation using turbine-specific data.

## 7. Future Improvements

- Extend the model to turbine-specific thermal analysis.
- Evaluate prediction accuracy using RMSE and MAE.
- Integrate suitable turbine geometry.
- Develop an interactive 3D visualization dashboard.
