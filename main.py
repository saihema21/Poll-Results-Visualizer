import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------
# LOAD DATA
# -------------------------
df = pd.read_csv("data/poll_data.csv")

# -------------------------
# CLEANING
# -------------------------
df = df.drop_duplicates()
df = df.dropna(subset=['Preferred Tool', 'Satisfaction (1-5)'])

df['Preferred Tool'] = df['Preferred Tool'].str.strip().str.title()
df['Satisfaction (1-5)'] = pd.to_numeric(df['Satisfaction (1-5)'], errors='coerce')
df['Timestamp'] = pd.to_datetime(df['Timestamp'])

# -------------------------
# FEATURE ENGINEERING
# -------------------------
df['Date'] = df['Timestamp'].dt.date
df['Feedback Length'] = df['Feedback'].astype(str).apply(len)

# -------------------------
# SAVE CLEAN DATA
# -------------------------
df.to_csv("data/cleaned_poll_data.csv", index=False)

# -------------------------
# VISUALIZATION
# -------------------------

# Bar Chart
plt.figure()
sns.countplot(x='Preferred Tool', data=df)
plt.title("Most Preferred Tools")
plt.savefig("outputs/bar_chart.png")
plt.close()

# Pie Chart
plt.figure()
df['Preferred Tool'].value_counts().plot.pie(autopct='%1.1f%%')
plt.title("Tool Share")
plt.ylabel("")
plt.savefig("outputs/pie_chart.png")
plt.close()

# Histogram
plt.figure()
sns.histplot(df['Satisfaction (1-5)'], bins=5)
plt.title("Satisfaction Distribution")
plt.savefig("outputs/histogram.png")
plt.close()

# Line Chart
daily = df.groupby('Date').size()

plt.figure()
daily.plot(kind='line', marker='o')
plt.title("Daily Responses")
plt.savefig("outputs/line_chart.png")
plt.close()

print("✅ Project executed successfully & charts saved!")
# -------------------------
# INSIGHTS GENERATION
# -------------------------

print("\n📊 INSIGHTS:")

# Most preferred tool
top_tool = df['Preferred Tool'].value_counts().idxmax()
print(f"👉 Most Preferred Tool: {top_tool}")

# Average satisfaction
avg_rating = df['Satisfaction (1-5)'].mean()
print(f"👉 Average Satisfaction Rating: {round(avg_rating, 2)}")

# Highest satisfaction count
high_rating = df[df['Satisfaction (1-5)'] >= 4].shape[0]
print(f"👉 Number of High Satisfaction Responses (4-5): {high_rating}")

# Total responses
total_responses = df.shape[0]
print(f"👉 Total Responses: {total_responses}")

# Most active day
most_active_day = df.groupby('Date').size().idxmax()
print(f"👉 Most Active Day: {most_active_day}")