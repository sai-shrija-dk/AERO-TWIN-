
import torch
import torch.nn as nn
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Reproducibility
torch.manual_seed(42)
np.random.seed(42)

# Device: CPU
device = torch.device("cpu")

# Thermal parameter (illustrative)
alpha = 0.1

# PINN neural network
class PINN(nn.Module):
    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(2, 64),
            nn.Tanh(),
            nn.Linear(64, 64),
            nn.Tanh(),
            nn.Linear(64, 64),
            nn.Tanh(),
            nn.Linear(64, 1)
        )

    def forward(self, x, t):
        inputs = torch.cat((x, t), dim=1)
        return self.network(inputs)


# Create model
model = PINN().to(device)

optimizer = torch.optim.Adam(
    model.parameters(), lr=0.001
)

# Training points
N_f = 1000
N_i = 200
N_b = 200

# Collocation points
x_f = torch.rand(N_f, 1, device=device)
t_f = torch.rand(N_f, 1, device=device)

x_f.requires_grad_(True)
t_f.requires_grad_(True)

# Initial condition: u(x, 0) = sin(pi*x)
x_i = torch.rand(N_i, 1, device=device)
t_i = torch.zeros_like(x_i)
u_i = torch.sin(np.pi * x_i)

# Boundary conditions: u(0,t) = u(1,t) = 0
t_b = torch.rand(N_b, 1, device=device)
x_b0 = torch.zeros_like(t_b)
x_b1 = torch.ones_like(t_b)

# Training
epochs = 2000

for epoch in range(epochs):

    optimizer.zero_grad()

    # Neural network prediction
    u = model(x_f, t_f)

    # First derivatives
    u_t = torch.autograd.grad(
        u, t_f,
        grad_outputs=torch.ones_like(u),
        create_graph=True
    )[0]

    u_x = torch.autograd.grad(
        u, x_f,
        grad_outputs=torch.ones_like(u),
        create_graph=True
    )[0]

    # Second spatial derivative
    u_xx = torch.autograd.grad(
        u_x, x_f,
        grad_outputs=torch.ones_like(u_x),
        create_graph=True
    )[0]

    # Heat equation residual
    residual = u_t - alpha * u_xx

    loss_physics = torch.mean(residual ** 2)

    # Initial condition loss
    u_initial = model(x_i, t_i)
    loss_initial = torch.mean((u_initial - u_i) ** 2)

    # Boundary condition loss
    u_boundary0 = model(x_b0, t_b)
    u_boundary1 = model(x_b1, t_b)

    loss_boundary = (
        torch.mean(u_boundary0 ** 2)
        + torch.mean(u_boundary1 ** 2)
    )

    # Total loss
    loss = (
        loss_physics
        + loss_initial
        + loss_boundary
    )

    loss.backward()
    optimizer.step()

    if epoch % 200 == 0:
        print(
            f"Epoch: {epoch}, "
            f"Total Loss: {loss.item():.6f}"
        )


# Generate temperature predictions
x_plot = torch.linspace(0, 1, 100).reshape(-1, 1)
t_plot = torch.full_like(x_plot, 0.2)

with torch.no_grad():
    predictions = model(x_plot, t_plot).cpu().numpy()

# Analytical reference solution
x_values = x_plot.cpu().numpy()
reference = (
    np.exp(-alpha * np.pi**2 * 0.2)
    * np.sin(np.pi * x_values)
)

# Save output
output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

plt.figure(figsize=(8, 5))
plt.plot(x_values, predictions, label="PINN Prediction")
plt.plot(
    x_values, reference,
    "--", label="Analytical Solution"
)

plt.xlabel("Position (x)")
plt.ylabel("Temperature (normalized)")
plt.title("AeroTwin - PINN Heat Equation")
plt.legend()
plt.grid(True)

plt.savefig(output_dir / "pinn_heat_prediction.png")
plt.show()

print("\nAeroTwin PINN training completed!")
print("Prediction graph saved in outputs/")
