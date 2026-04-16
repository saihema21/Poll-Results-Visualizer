import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📊 Poll Results Dashboard")

# Load data
df = pd.read_csv("data/cleaned_poll_data.csv")

# Show data
st.subheader("📄 Dataset Preview")
st.write(df.head())

# Bar Chart
st.subheader("📊 Most Preferred Tools")
fig1, ax1 = plt.subplots()
sns.countplot(x='Preferred Tool', data=df, ax=ax1)
st.pyplot(fig1)

# Pie Chart
st.subheader("🥧 Tool Share")
fig2, ax2 = plt.subplots()
df['Preferred Tool'].value_counts().plot.pie(autopct='%1.1f%%', ax=ax2)
ax2.set_ylabel("")
st.pyplot(fig2)

# Histogram
st.subheader("📈 Satisfaction Distribution")
fig3, ax3 = plt.subplots()
sns.histplot(df['Satisfaction (1-5)'], bins=5, ax=ax3)
st.pyplot(fig3)

# Insights
st.subheader("🧠 Key Insights")

top_tool = df['Preferred Tool'].value_counts().idxmax()
avg_rating = df['Satisfaction (1-5)'].mean()

st.write(f"👉 Most Preferred Tool: {top_tool}")
st.write(f"👉 Average Satisfaction: {round(avg_rating, 2)}")