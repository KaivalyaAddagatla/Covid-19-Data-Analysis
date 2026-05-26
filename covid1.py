# Import required libraries
import pandas as pd              # For data handling
import matplotlib.pyplot as plt  # For plotting graphs
import seaborn as sns            # For better visualization (optional)

# Load the dataset from your system
df = pd.read_csv("C:/Users/CHINNARI/Downloads/archive (2)/owid-covid-data.csv")

# Filter only India data from the dataset
india = df[df['location'] == 'India'].copy()

# Convert 'date' column to datetime format (important for time series plotting)
india['date'] = pd.to_datetime(india['date'])

# Replace missing values (NaN) with 0 to avoid errors in plotting
india = india.fillna(0)

# -------------------------------
# Plot 1: Total COVID Cases
# -------------------------------

# Set figure size
plt.figure(figsize=(10,5))

# Plot date vs total cases
plt.plot(india['date'], india['total_cases'])

# Add title and labels
plt.title("Total COVID Cases in India")
plt.xlabel("Date")
plt.ylabel("Cases")

# Rotate x-axis labels for better readability
plt.xticks(rotation=45)

# Display the graph
plt.show()

# -------------------------------
# Plot 2: Total COVID Deaths
# -------------------------------

# Set figure size
plt.figure(figsize=(10,5))

# Plot date vs total deaths
plt.plot(india['date'], india['total_deaths'])

# Add title and labels
plt.title("Total COVID Deaths in India")
plt.xlabel("Date")
plt.ylabel("Deaths")

# Rotate x-axis labels
plt.xticks(rotation=45)

# Display the graph
plt.show()
