
import torch
import torch.nn as nn
import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path

# Reproducibility
torch.manual_seed(42)
np.random.seed(42)

device = torch.device("cpu")

# Illustrative thermal diffusivity
alpha = 0.1

# Output directory
output_dir = Path("outputs")
output_dir.mkdir(exist_ok=True)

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
        return self.network(torch.cat((x, t), dim=1))


# Initialize model and optimizer
model = PINN().to(device)
optimizer = torch.optim.Adam(
    model.parameters(), lr=0.001
)

# Training data
N_f = 1000
N_i = 200
N_b = 200

x_f = torch.rand(N_f, 1, device=device)
t_f = torch.rand(N_f, 1, device=device)

x_f.requires_grad_(True)
t_f.requires_grad_(True)

# Initial condition
x_i = torch.rand(N_i, 1, device=device)
t_i = torch.zeros_like(x_i)
u_i = torch.sin(np.pi * x_i)

# Boundary conditions
t_b = torch.rand(N_b, 1, device=device)
x_b0 = torch.zeros_like(t_b)
x_b1 = torch.ones_like(t_b)

# Training configuration
epochs = 2000

total_loss_history = []
physics_loss_history = []
initial_loss_history = []
boundary_loss_history = []

print("Starting AeroTwin PINN training...")
print("Device:", device)

# Training loop
for epoch in range(epochs):

    optimizer.zero_grad()

    u = model(x_f, t_f)

    u_t = torch.autograd.grad(
        u, t_f,
        grad_outputs=torch.ones_like(u),
        create_graph=True
    )[0]

    u_x = torch.autograd.grad(
        u, x_f,
        grad_outputs=torch.ones_like(u_x) if False else torch.ones_like(u),
        create_graph=True
    )[0]

    u_xx = torch.autograd.grad(
        u_x, x_f,
        grad_outputs=torch.ones_like(u_x),
        create_graph=True
    )[0]

    # Physics equation residual
    residual = u_t - alpha * u_xx
    loss_physics = torch.mean(residual ** 2)

    # Initial condition loss
    u_initial = model(x_i, t_i)
    loss_initial = torch.mean((u_initial - u_i) ** 2)

    # Boundary condition loss
    loss_boundary = (
        torch.mean(model(x_b0, t_b) ** 2)
        + torch.mean(model(x_b1, t_b) ** 2)
    )

    # Total loss
    loss = (
        loss_physics
        + loss_initial
        + loss_boundary
    )

    loss.backward()
    optimizer.step()

    # Store loss values
    total_loss_history.append(loss.item())
    physics_loss_history.append(loss_physics.item())
    initial_loss_history.append(loss_initial.item())
    boundary_loss_history.append(loss_boundary.item())

    if epoch % 200 == 0:
        print(
            f"Epoch {epoch}/{epochs} | "
            f"Total Loss: {loss.item():.6f}"
        )

print("\nTraining completed!")

# Prediction
x_plot = torch.linspace(0, 1, 100).reshape(-1, 1)
t_plot = torch.full_like(x_plot, 0.2)

with torch.no_grad():
    predictions = model(x_plot, t_plot).cpu().numpy()

x_values = x_plot.cpu().numpy()

# Analytical reference solution
reference = (
    np.exp(-alpha * np.pi**2 * 0.2)
    * np.sin(np.pi * x_values)
)

# Calculate RMSE
rmse = np.sqrt(np.mean((predictions - reference) ** 2))

print(f"Prediction RMSE: {rmse:.6f}")

# Save prediction graph
plt.figure(figsize=(8, 5))
plt.plot(x_values, predictions, label="PINN Prediction")
plt.plot(x_values, reference, "--", label="Analytical Solution")
plt.xlabel("Position")
plt.ylabel("Normalized Temperature")
plt.title("AeroTwin - Heat Equation Prediction")
plt.legend()
plt.grid(True)
plt.savefig(output_dir / "pinn_heat_prediction.png")
plt.close()

# Save training loss graph
plt.figure(figsize=(9, 5))
plt.plot(total_loss_history, label="Total Loss")
plt.plot(physics_loss_history, label="Physics Loss")
plt.plot(initial_loss_history, label="Initial Loss")
plt.plot(boundary_loss_history, label="Boundary Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("AeroTwin - PINN Training Performance")
plt.legend()
plt.grid(True)
plt.savefig(output_dir / "pinn_training_performance.png")
plt.close()

# Save prediction CSV
with open(output_dir / "predictions.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Position", "PINN_Prediction", "Reference"])
    for x, pred, ref in zip(x_values.flatten(),
                            predictions.flatten(),
                            reference.flatten()):
        writer.writerow([x, pred, ref])

# Save training history
with open(output_dir / "training_history.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Epoch", "Total_Loss",
        "Physics_Loss", "Initial_Loss", "Boundary_Loss"
    ])

    for i in range(epochs):
        writer.writerow([
            i,
            total_loss_history[i],
            physics_loss_history[i],
            initial_loss_history[i],
            boundary_loss_history[i]
        ])

# Save trained model
torch.save(model.state_dict(), output_dir / "pinn_model.pth")

print("\nAeroTwin experiment completed!")
print("Results saved in:", output_dir)
print("Model saved successfully!")
reference = (
    np.exp(-alpha * np.pi**2 * 0.2)
    * np.sin(np.pi * x_values)
)
# Evaluate prediction accuracy
mse = np.mean((predictions - reference) ** 2)
mae = np.mean(np.abs(predictions - reference))

print("\nPINN Model Evaluation")
print(f"Mean Squared Error (MSE): {mse:.6f}")
print(f"Mean Absolute Error (MAE): {mae:.6f}")