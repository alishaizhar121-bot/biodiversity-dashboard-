import streamlit as st
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 1. PAGE SETUP
# ==========================================
st.set_page_config(page_title="Pakistan Biodiversity Dashboard", layout="wide")

sns.set_theme(style="whitegrid")

# ==========================================
# 2. LOAD DATA
# ==========================================
@st.cache_data
def load_data():
    file_name = "0036161-260519110011954.csv"

    if not os.path.exists(file_name):
        st.error(f"Missing file: {file_name}")
        st.stop()

    # on_bad_lines='skip' — line 88 jैसी corrupt lines ko ignore karta hai
    # engine='python' — zyada flexible parser
    df = pd.read_csv(file_name, on_bad_lines='skip', engine='python', sep='\t')

    return df


df_raw = load_data()

st.write("### Dataset Preview")
st.dataframe(df_raw.head())

# ==========================================
# 3. FILTERS
# ==========================================
st.sidebar.header("Filters")

df_filtered = df_raw.copy()

# Kingdom filter
if "kingdom" in df_filtered.columns:
    kingdoms = df_filtered["kingdom"].dropna().unique()
    selected_kingdoms = st.sidebar.multiselect("Kingdom", kingdoms, default=list(kingdoms))
    df_filtered = df_filtered[df_filtered["kingdom"].isin(selected_kingdoms)]

# Taxon rank filter
if "taxonRank" in df_filtered.columns:
    ranks = df_filtered["taxonRank"].dropna().unique()
    selected_ranks = st.sidebar.multiselect("Taxon Rank", ranks, default=list(ranks))
    df_filtered = df_filtered[df_filtered["taxonRank"].isin(selected_ranks)]

# Scientific name search
if "scientificName" in df_filtered.columns:
    search = st.sidebar.text_input("Search Species")
    if search:
        df_filtered = df_filtered[df_filtered["scientificName"].str.contains(search, case=False, na=False)]

# ==========================================
# 4. KPI METRICS
# ==========================================
st.title("🇵🇰 Pakistan Biodiversity Dashboard")

c1, c2, c3 = st.columns(3)

c1.metric("Total Records", len(df_filtered))
c2.metric("Unique Species", df_filtered["scientificName"].nunique() if "scientificName" in df_filtered.columns else 0)
c3.metric("Kingdoms", df_filtered["kingdom"].nunique() if "kingdom" in df_filtered.columns else 0)

st.markdown("---")

# ==========================================
# 5. CHARTS (10 VISUALS)
# ==========================================

# 1 Pie Chart - Kingdom distribution
if "kingdom" in df_filtered.columns and not df_filtered["kingdom"].dropna().empty:
    fig, ax = plt.subplots()
    data = df_filtered["kingdom"].value_counts()
    ax.pie(data, labels=data.index, autopct="%1.1f%%")
    ax.set_title("1. Kingdom Distribution")
    st.pyplot(fig)
    plt.close(fig)

# 2 Bar chart - Kingdom counts
if "kingdom" in df_filtered.columns and not df_filtered["kingdom"].dropna().empty:
    fig, ax = plt.subplots()
    data = df_filtered["kingdom"].value_counts()
    sns.barplot(x=data.values, y=data.index, ax=ax)
    ax.set_title("2. Kingdom Counts")
    ax.set_xlabel("Count")
    st.pyplot(fig)
    plt.close(fig)

# 3 Bar - Top Phylum
if "phylum" in df_filtered.columns and not df_filtered["phylum"].dropna().empty:
    fig, ax = plt.subplots()
    phylum = df_filtered["phylum"].value_counts().head(10)
    sns.barplot(x=phylum.values, y=phylum.index, ax=ax)
    ax.set_title("3. Top 10 Phyla")
    ax.set_xlabel("Count")
    st.pyplot(fig)
    plt.close(fig)

# 4 Bar - Taxonomic Status (line chart on categorical data looks bad, using bar instead)
if "taxonomicStatus" in df_filtered.columns and not df_filtered["taxonomicStatus"].dropna().empty:
    fig, ax = plt.subplots()
    status = df_filtered["taxonomicStatus"].value_counts()
    sns.barplot(x=status.values, y=status.index, ax=ax)
    ax.set_title("4. Taxonomic Status Distribution")
    ax.set_xlabel("Count")
    st.pyplot(fig)
    plt.close(fig)

# 5 Histogram - numberOfOccurrences
if "numberOfOccurrences" in df_filtered.columns and not df_filtered["numberOfOccurrences"].dropna().empty:
    fig, ax = plt.subplots()
    sns.histplot(df_filtered["numberOfOccurrences"].dropna(), kde=True, ax=ax)
    ax.set_title("5. Occurrence Distribution")
    st.pyplot(fig)
    plt.close(fig)

# 6 Boxplot - occurrences by kingdom
if "numberOfOccurrences" in df_filtered.columns and "kingdom" in df_filtered.columns:
    fig, ax = plt.subplots()
    sns.boxplot(data=df_filtered, x="kingdom", y="numberOfOccurrences", ax=ax)
    ax.set_title("6. Occurrences by Kingdom")
    plt.xticks(rotation=20)
    st.pyplot(fig)
    plt.close(fig)

# 7 Top Species
if "scientificName" in df_filtered.columns and not df_filtered["scientificName"].dropna().empty:
    fig, ax = plt.subplots()
    top_species = df_filtered["scientificName"].value_counts().head(10)
    sns.barplot(x=top_species.values, y=top_species.index, ax=ax)
    ax.set_title("7. Top 10 Species")
    ax.set_xlabel("Count")
    st.pyplot(fig)
    plt.close(fig)

# 8 Taxon Rank Distribution
if "taxonRank" in df_filtered.columns and not df_filtered["taxonRank"].dropna().empty:
    fig, ax = plt.subplots()
    rank = df_filtered["taxonRank"].value_counts()
    sns.barplot(x=rank.values, y=rank.index, ax=ax)
    ax.set_title("8. Taxon Rank Distribution")
    ax.set_xlabel("Count")
    st.pyplot(fig)
    plt.close(fig)

# 9 Top Families
if "family" in df_filtered.columns and not df_filtered["family"].dropna().empty:
    fig, ax = plt.subplots()
    fam = df_filtered["family"].value_counts().head(10)
    sns.barplot(x=fam.values, y=fam.index, ax=ax)
    ax.set_title("9. Top 10 Families")
    ax.set_xlabel("Count")
    st.pyplot(fig)
    plt.close(fig)

# 10 Top Genera
if "genus" in df_filtered.columns and not df_filtered["genus"].dropna().empty:
    fig, ax = plt.subplots()
    gen = df_filtered["genus"].value_counts().head(10)
    sns.barplot(x=gen.values, y=gen.index, ax=ax)
    ax.set_title("10. Top 10 Genera")
    ax.set_xlabel("Count")
    st.pyplot(fig)
    plt.close(fig)

st.success("Dashboard successfully loaded ✔️")
