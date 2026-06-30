import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Page config
st.set_page_config(
    page_title="HR Analytics Executive Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling (Slate Blue & White Theme)
st.markdown("""
<style>
    .reportview-container {
        background: #F4F6F9;
    }
    .main-title {
        color: #1F4E79;
        font-family: 'Segoe UI', Arial, sans-serif;
        font-weight: bold;
        margin-bottom: 20px;
    }
    .kpi-card {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
        text-align: center;
    }
    .kpi-val {
        font-size: 28px;
        font-weight: bold;
        color: #1F4E79;
        margin: 5px 0;
    }
    .kpi-label {
        font-size: 14px;
        color: #718096;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
</style>
""", unsafe_allow_html=True)

# 1. Load Cleaned Dataset using Relative Path
@st.cache_data
def load_data():
    # Relative path which works locally and on Streamlit Cloud
    path = os.path.join("data", "hr_data_cleaned.csv")
    if os.path.exists(path):
        df = pd.read_csv(path)
        # Convert Hire_Date to datetime
        df['Hire_Date'] = pd.to_datetime(df['Hire_Date'])
        return df
    else:
        st.error(f"Dataset not found at '{path}'. Please run 'python scripts/hr_analysis.py' first.")
        return None

df = load_data()

if df is not None:
    # Sidebar Slicers/Filters
    st.sidebar.image("https://img.icons8.com/color/96/000000/analytics.png", width=80)
    st.sidebar.markdown("<h2 style='color:#1F4E79;'>Dashboard Slicers</h2>", unsafe_allow_html=True)
    
    # 1. Department Filter
    all_depts = ["All"] + list(df['Department'].unique())
    selected_dept = st.sidebar.selectbox("Select Department", all_depts)
    
    # 2. Gender Filter
    all_genders = ["All"] + list(df['Gender'].unique())
    selected_gender = st.sidebar.selectbox("Select Gender", all_genders)
    
    # 3. Overtime Filter
    all_ot = ["All"] + list(df['Overtime'].unique())
    selected_ot = st.sidebar.selectbox("Overtime Requirement", all_ot)

    # Apply Filters to dataframe
    filtered_df = df.copy()
    if selected_dept != "All":
        filtered_df = filtered_df[filtered_df['Department'] == selected_dept]
    if selected_gender != "All":
        filtered_df = filtered_df[filtered_df['Gender'] == selected_gender]
    if selected_ot != "All":
        filtered_df = filtered_df[filtered_df['Overtime'] == selected_ot]

    # Dashboard Main Title
    st.markdown("<h1 class='main-title'>📊 HR Analytics Executive Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("---")

    # 2. KPI Cards Row
    total_emp = len(filtered_df)
    attr_count = len(filtered_df[filtered_df['Attrition'] == 'Yes'])
    active_emp = total_emp - attr_count
    attr_rate = (attr_count / total_emp * 100) if total_emp > 0 else 0
    avg_salary = filtered_df['Salary'].mean() if total_emp > 0 else 0
    avg_exp = filtered_df['Experience'].mean() if total_emp > 0 else 0

    col1, col2, col3, col4, col5, col6 = st.columns(6)
    
    with col1:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>Total Employees</div><div class='kpi-val'>{total_emp:,}</div></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>Active Staff</div><div class='kpi-val' style='color:#2ecc71;'>{active_emp:,}</div></div>", unsafe_allow_html=True)
    with col3:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>Attrition Count</div><div class='kpi-val' style='color:#d9534f;'>{attr_count:,}</div></div>", unsafe_allow_html=True)
    with col4:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>Attrition Rate</div><div class='kpi-val' style='color:#d9534f;'>{attr_rate:.1f}%</div></div>", unsafe_allow_html=True)
    with col5:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>Avg Salary</div><div class='kpi-val'>${avg_salary:,.0f}</div></div>", unsafe_allow_html=True)
    with col6:
        st.markdown(f"<div class='kpi-card'><div class='kpi-label'>Avg Experience</div><div class='kpi-val'>{avg_exp:.1f} Yrs</div></div>", unsafe_allow_html=True)

    st.markdown("###")

    # 3. Visualizations Layout
    col_left, col_right = st.columns([1, 1])

    # Left Column Visuals
    with col_left:
        # Visual 1: Attrition by Department
        st.markdown("#### Attrition analysis by Department")
        if total_emp > 0:
            fig, ax = plt.subplots(figsize=(6, 3.5))
            attr_dept = pd.crosstab(filtered_df['Department'], filtered_df['Attrition'], normalize='index') * 100
            attr_dept.plot(kind='bar', stacked=True, color=['#2ecc71', '#d9534f'], ax=ax)
            ax.set_ylabel("Percentage (%)")
            ax.set_xlabel("Department")
            plt.xticks(rotation=0)
            plt.legend(title="Attrition", labels=["Active", "Left"])
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()
        else:
            st.warning("No data available for the selected filters.")

        # Visual 2: Overtime vs Attrition
        st.markdown("#### Overtime Impact on Attrition")
        if total_emp > 0:
            fig, ax = plt.subplots(figsize=(6, 3.5))
            ot_attr = pd.crosstab(filtered_df['Overtime'], filtered_df['Attrition'])
            ot_attr.plot(kind='bar', stacked=True, color=['#1F4E79', '#d9534f'], ax=ax)
            ax.set_ylabel("Employee Count")
            ax.set_xlabel("Required Overtime")
            plt.xticks(rotation=0)
            plt.legend(title="Attrition", labels=["Stayed", "Left"])
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()

    # Right Column Visuals
    with col_right:
        # Visual 3: Experience vs Salary
        st.markdown("#### Experience vs Salary Trend")
        if total_emp > 0:
            fig, ax = plt.subplots(figsize=(6, 3.5))
            sns.scatterplot(data=filtered_df, x="Experience", y="Salary", hue="Department", alpha=0.7, ax=ax)
            # Add line of best fit if more than 2 points
            if len(filtered_df) > 2:
                m, b = np.polyfit(filtered_df['Experience'], filtered_df['Salary'], 1)
                ax.plot(filtered_df['Experience'], m*filtered_df['Experience'] + b, color='#2C3E50', linestyle='--', linewidth=1.5)
            ax.set_xlabel("Years of Experience")
            ax.set_ylabel("Salary ($)")
            plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left', fontsize='small')
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()

        # Visual 4: Salary Distribution Boxplot
        st.markdown("#### Salary Distribution by Department")
        if total_emp > 0:
            fig, ax = plt.subplots(figsize=(6, 3.5))
            sns.boxplot(data=filtered_df, x="Department", y="Salary", palette="Blues", ax=ax)
            ax.set_xlabel("Department")
            ax.set_ylabel("Salary ($)")
            plt.tight_layout()
            st.pyplot(fig)
            plt.close()

    st.markdown("---")
    st.markdown("💡 *Tip: Use the sidebar filters to dynamically filter all visualizations and metrics in real-time.*")
