import torch

x = torch.arange(1,13)
print("Original:",x)
print("Shape:",x.shape)

#Reshape into 3 rows and 4 columns 
matrix = x.reshape(3,4)
print("reshaped matrix:", matrix)
print("new shape:", matrix.shape)

# Transpose
print("Transpose:", matrix.T)

# Add a dimension
y= matrix.unsqueeze(2)
print("Unsqueese :", y.shape)

# remove dimension
z=y.squeeze(2)
print("new dimension:", z.shape)

