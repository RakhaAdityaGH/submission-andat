import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Load data
DATA_PATH = Path(__file__).resolve().parent / "hour_df.csv"
df = pd.read_csv(DATA_PATH)

# Sidebar filter
st.sidebar.header("Filter")
selected_year = st.sidebar.multiselect("Pilih Tahun", options=[2011, 2012], default=[2011, 2012])

if selected_year:
    visual_df = df[df['yr'].isin(selected_year)]
else:
    visual_df = df.copy()


color_palette = sns.color_palette("Greens", n_colors=2)

# Title
st.title("Dashboard Analisis Penyewaan Sepeda")


# Question 1
st.header("1. Pola Penyewaan Sepeda Berdasarkan Kondisi Cuaca (2011 & 2012)")

# Group data for weather
cuaca = visual_df.groupby(['yr', 'weathersit'], observed=False).agg({'cnt': 'sum'}).reset_index()

# Create bar chart
fig1, ax1 = plt.subplots(figsize=(10, 5))
sns.barplot(data=cuaca, x='weathersit', y='cnt', hue='yr', palette=color_palette, ax=ax1)
ax1.set_title('Jumlah Penyewaan Sepeda Berdasarkan Kondisi Cuaca (2011 & 2012)', fontsize=16)
ax1.set_xlabel('Kondisi Cuaca', fontsize=10)
ax1.set_ylabel('Jumlah Penyewaan', fontsize=10)
ax1.grid(axis='y', linestyle='--', alpha=0.5)
for container in ax1.containers:
    ax1.bar_label(container, fmt='%.0f', label_type='edge', fontsize=9)
plt.tight_layout()
st.pyplot(fig1)


# Question 2
st.header("2. Perbedaan Jumlah Penyewaan Sepeda antara Hari Kerja dan Hari Libur (2011-2012)")

# Group data for working day
hari = visual_df.groupby(['yr', 'workingday'], observed=False).agg({'cnt': 'sum'}).reset_index()

# Create bar chart
fig2, ax2 = plt.subplots(figsize=(10, 5))
sns.barplot(data=hari, x='workingday', y='cnt', hue='yr', palette=color_palette, ax=ax2)
ax2.set_title('Perbandingan Penyewaan Sepeda antara Hari Kerja dan Hari Libur (2011-2012)', fontsize=14)
ax2.set_xlabel('Tipe Hari', fontsize=10)
ax2.set_ylabel('Jumlah Penyewaan', fontsize=10)
ax2.grid(axis='y', linestyle='--', alpha=0.5)
for container in ax2.containers:
    ax2.bar_label(container, fmt='%.0f', label_type='edge', fontsize=9)
plt.tight_layout()
st.pyplot(fig2)

# Question 3
st.header("3. Jumlah Penyewaan Sepeda Berdasarkan Kategori Waktu Harian")

# Ensure time_of_day exists and has correct order
if 'time_of_day' not in visual_df.columns:
    def get_time_of_day(hour):
        if 0 <= hour < 6:
            return 'Night'
        elif 6 <= hour < 12:
            return 'Morning'
        elif 12 <= hour < 18:
            return 'Afternoon'
        else:
            return 'Evening'

    visual_df['time_of_day'] = visual_df['hr'].apply(get_time_of_day)

order = ['Morning', 'Afternoon', 'Evening', 'Night']
visual_df['time_of_day'] = pd.Categorical(visual_df['time_of_day'], categories=order, ordered=True)

waktu_rental = visual_df.groupby(['yr', 'time_of_day'], observed=False).agg({'cnt': 'sum'}).reset_index()

fig3, ax3 = plt.subplots(figsize=(10, 5))
sns.barplot(data=waktu_rental, x='time_of_day', y='cnt', hue='yr', palette='viridis', ax=ax3)
ax3.set_title('Jumlah Penyewaan Sepeda Berdasarkan Kategori Waktu Harian (2011 & 2012)', fontsize=14)
ax3.set_xlabel('Kategori Waktu Harian', fontsize=10)
ax3.set_ylabel('Jumlah Penyewaan', fontsize=10)
ax3.grid(axis='y', linestyle='--', alpha=0.5)
for container in ax3.containers:
    ax3.bar_label(container, fmt='%.0f', label_type='edge', fontsize=9)
plt.tight_layout()
st.pyplot(fig3)
