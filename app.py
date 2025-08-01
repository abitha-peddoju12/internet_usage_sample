import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import altair as alt
from my_analyzer import detect_anomaly
from recommender import generate_recommender

st.set_page_config(page_title="Network Usage Analyzer")
st.title("Network Usage Analysis")

tab1, tab2 = st.tabs(["Dashboard", "Bot Assistant"])

with tab1:
    st.header("Dashboard of Analysis")
    uploaded_file = st.file_uploader("Upload your CSV file")

    if uploaded_file:
        df = pd.read_csv(uploaded_file, parse_dates=['timestamp'])

        # Validation
        required_columns = {'timestamp', 'device', 'application', 'data_mb'}
        if not required_columns.issubset(df.columns):
            st.error(f"CSV must contain columns: {required_columns}")
            st.stop()

        # Extract useful time info
        df['date'] = df['timestamp'].dt.date
        df['hour'] = df['timestamp'].dt.hour

        # ---- PIE CHART: Device vs Total MBs ----
        st.subheader("Pie Chart: Device-wise Total Data Usage (MB)")
        device_data = df.groupby('device')['data_mb'].sum()
        fig1, ax1 = plt.subplots()
        ax1.pie(device_data, labels=device_data.index, autopct='%1.1f%%', startangle=140)
        ax1.axis('equal')
        st.pyplot(fig1)

        # ---- BAR CHART: Application vs Total MBs ----
        st.subheader("Bar Chart: Application-wise Data Usage")
        app_data = df.groupby('application')['data_mb'].sum().sort_values(ascending=False).reset_index()
        bar_chart = alt.Chart(app_data).mark_bar().encode(
            x=alt.X('application', sort='-y'),
            y='data_mb',
            tooltip=['application', 'data_mb']
        ).properties(height=300)
        st.altair_chart(bar_chart, use_container_width=True)

        # ---- HEATMAP: Application vs Date ----
        st.subheader("Heatmap: Application Usage by Date")
        heatmap_data = df.pivot_table(index='application', columns='date', values='data_mb', aggfunc='sum').fillna(0)
        fig2, ax2 = plt.subplots(figsize=(12, 6))
        sns.heatmap(heatmap_data, cmap="YlGnBu", annot=True, fmt=".1f", linewidths=.5, ax=ax2)
        st.pyplot(fig2)

        # ---- Anomaly Detection ----
        st.subheader("Anomaly Detection")
        print("Available columns in df:", df.columns)  # Debug print
        df.columns = df.columns.str.strip().str.lower()  # Normalize column names
        anomalies = detect_anomaly(df)  # Custom function in analyzer.py
        st.dataframe(anomalies[anomalies['anomaly'] == -1])

        # ---- Recommendations ----
        st.subheader("Recommendations")
        for rec in generate_recommender(df):  # Custom function in recommender.py
            st.info(rec)

        st.caption("@ Copyright Abitha 2025")

with tab2:
    st.header("Bot Assistant")
    user_input = st.text_input("Ask a question related to data usage or optimization:")
    if user_input:
        st.subheader("Answer:")
        st.info("This will be connected to a chatbot or rules engine.")
