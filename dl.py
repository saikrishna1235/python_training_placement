
# 1. IMPORT LIBRARIES
import numpy as np
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import TensorDataset, DataLoader
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_digits

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# 2. LOAD DATASET (example: Digits)
data = load_digits()
X, y = data.data.astype(np.float32), data.target

# 3. PREPROCESS
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

X_train = torch.tensor(X_train, dtype=torch.float32)
X_test = torch.tensor(X_test, dtype=torch.float32)
y_train = torch.tensor(y_train, dtype=torch.long)
y_test = torch.tensor(y_test, dtype=torch.long)

train_loader = DataLoader(
    TensorDataset(X_train, y_train), batch_size=32, shuffle=True
)

# 4. DEFINE MODEL (ANN example)
model = nn.Sequential(
    nn.Linear(X.shape[1], 64),
    nn.ReLU(),
    nn.Linear(64, len(np.unique(y)))
).to(device)

# 5. LOSS AND OPTIMIZER
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 6. TRAIN
losses = []
for epoch in range(10):
    model.train()
    total_loss = 0

    for x, target in train_loader:
        x, target = x.to(device), target.to(device)
        output = model(x)
        loss = criterion(output, target)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total_loss += loss.item()

    losses.append(total_loss / len(train_loader))
    print("Epoch:", epoch + 1, "Loss:", losses[-1])

# 7. TEST
model.eval()
with torch.no_grad():
    predictions = model(X_test.to(device)).argmax(dim=1).cpu().numpy()

accuracy = np.mean(predictions == y_test.numpy())
print("Test Accuracy:", accuracy * 100, "%")

# 8. PLOT
plt.plot(losses)
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.title("Training Loss")
plt.show()

# 9. CONCLUSION
print("Model training and evaluation completed.")
