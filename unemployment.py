import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Unemployment in India.csv")

# Display first 5 rows
print(df.head())
# Display basic information about the dataset
print("\nDataset Information:")
print(df.info())

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Display statistical information
print("\nStatistical Summary:")
print(df.describe())
# Step 4: Data Cleaning

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Remove rows containing missing values
df = df.dropna()

# Convert Date column into date format
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# Check missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# Display cleaned dataset
print("\nCleaned Dataset:")
print(df.head())

# Check new dataset shape
print("\nShape After Cleaning:")
print(df.shape)
# Step 5: Unemployment Rate Visualization

# Group data by date
unemployment_trend = df.groupby('Date')['Estimated Unemployment Rate (%)'].mean()

# Create line graph
plt.figure(figsize=(12, 6))

plt.plot(unemployment_trend.index,
         unemployment_trend.values,
         marker='o')

plt.title('Unemployment Rate in India Over Time')
plt.xlabel('Date')
plt.ylabel('Unemployment Rate (%)')

plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.show()
# Step 6: COVID-19 Impact Analysis

# Extract year from Date
df['Year'] = df['Date'].dt.year

# Calculate average unemployment rate by year
covid_analysis = df.groupby('Year')['Estimated Unemployment Rate (%)'].mean()

print("\nCOVID-19 Impact Analysis:")
print(covid_analysis)

# Create bar chart
plt.figure(figsize=(10, 5))

covid_analysis.plot(kind='bar')

plt.title('Impact of COVID-19 on Unemployment in India')
plt.xlabel('Year')
plt.ylabel('Average Unemployment Rate (%)')

plt.xticks(rotation=0)
plt.grid(axis='y')

plt.tight_layout()
plt.show()
# Step 7: State-wise Unemployment Analysis

state_unemployment = df.groupby('Region')['Estimated Unemployment Rate (%)'].mean()

# Sort unemployment rates
state_unemployment = state_unemployment.sort_values(ascending=False)

print("\nState-wise Average Unemployment Rate:")
print(state_unemployment)

# Create bar graph
plt.figure(figsize=(12, 6))

state_unemployment.plot(kind='bar', color='skyblue')

plt.title('Average Unemployment Rate by State in India')
plt.xlabel('States')
plt.ylabel('Average Unemployment Rate (%)')

plt.xticks(rotation=90)
plt.tight_layout()
plt.show()
# Step 8: Rural vs Urban Unemployment Analysis

area_unemployment = df.groupby('Area')['Estimated Unemployment Rate (%)'].mean()

print("\nRural vs Urban Unemployment Rate:")
print(area_unemployment)

# Create bar graph
plt.figure(figsize=(8, 5))

area_unemployment.plot(kind='bar', color=['orange', 'skyblue'])

plt.title('Rural vs Urban Unemployment in India')
plt.xlabel('Area')
plt.ylabel('Average Unemployment Rate (%)')

plt.xticks(rotation=0)
plt.grid(axis='y')

plt.tight_layout()
plt.show()
# Step 9: Project Insights

print("\n========== PROJECT INSIGHTS ==========")

# Overall average unemployment rate
overall_rate = df['Estimated Unemployment Rate (%)'].mean()
print("Overall Average Unemployment Rate:", round(overall_rate, 2), "%")

# State with highest unemployment
highest_state = state_unemployment.idxmax()
print("State with Highest Unemployment:", highest_state)

# State with lowest unemployment
lowest_state = state_unemployment.idxmin()
print("State with Lowest Unemployment:", lowest_state)

# Area with highest unemployment
highest_area = area_unemployment.idxmax()
print("Area with Higher Unemployment:", highest_area)

print("\n========== PROJECT COMPLETED ==========")