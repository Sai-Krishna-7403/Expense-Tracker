import matplotlib.pyplot as plt
import numpy as np

x=np.array([1,2,3,4,56])
y=np.array([100,200,73,266,366])

plt.plot(x,marker="o")
plt.plot(y)
plt.title("x and y axis ")
plt.xlabel("x-axis",fontsize=20)
plt.ylabel("y-axis")
plt.tick_params(axis="both",colors="red")
plt.grid()
plt.show()