import torch

# Create tensor
a=torch.tensor([10,20,30,40])
b=torch.tensor([1,2,3,4])

print("Tensor A :",a)
print("Tensor B :",b)

# 2. Mathematical Operation
print("Addition :", a + b)
print("Multiplication :", a*b)
print("mean :", a.float().mean())

#Create Matrix
matrix=torch.randn(3,3)
print(matrix)
print("Shape :", matrix.shape)

result = torch.matmul(matrix, matrix)
print("Matrix Multiplication :", result)

# Check GPu
device = "cuda" if torch.cuda.is_available() else "cpu"
print("Selected Device :", device)

# Move tensor to GPU
x= torch.randn(1000, 1000).to(device)
print("tensor device :", x.device)