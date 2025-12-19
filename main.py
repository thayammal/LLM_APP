#Git Bash
import numpy as np
import matplotlib.pyplot as plt

# Generate sample data
x = np.linspace(0, 10, 100) 
y = np.sin(x)
print(x)
# Create the plot
plt.plot(x, y)
plt.title('Sine Wave')