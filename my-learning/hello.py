import torch
import numpy as np

print("AI Engineering From Scratch")
print("Python environment ready")

a = np.array([1, 2, 3])

print("Vector:", a)
print("Dot product:", np.dot(a, a))

print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))