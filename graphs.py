import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz

x = np.arange(0, 101, 1)

low = fuzz.trimf(x, [0, 0, 40])
medium = fuzz.trimf(x, [20, 50, 80])
high = fuzz.trimf(x, [60, 100, 100])

plt.figure(figsize=(8, 5))
plt.plot(x, low, label='Low')
plt.plot(x, medium, label='Medium')
plt.plot(x, high, label='High')

plt.title("Traffic Density Membership Functions")
plt.xlabel("Traffic Density")
plt.ylabel("Membership Value")
plt.legend()
plt.grid(True)

plt.savefig("traffic_membership.png")
plt.show()