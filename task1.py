import pandas as pd
import matplotlib.pyplot as plt

# Read the dataset
df = pd.read_csv("world_population.csv", skiprows=4)

# Create histogram
plt.figure(figsize=(10, 6))

plt.hist(df['2024'].dropna(), bins=20)

plt.title("Distribution of Population in 2024")
plt.xlabel("Population")
plt.ylabel("Number of Countries")

# Save graph as PNG file
plt.savefig("population_histogram.png")

# Confirmation message
print("Image saved successfully!")

# Display graph
plt.show()