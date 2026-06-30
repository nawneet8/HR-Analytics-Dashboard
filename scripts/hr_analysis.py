import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for professional aesthetics
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16,
    'figure.dpi': 150
})

# Define Professional Color Palette
PRIMARY_BLUE = "#1f4e79"   # Dark Navy
SECONDARY_BLUE = "#4a90e2" # Slate Blue
LIGHT_BLUE = "#a1c4fd"     # Soft Sky Blue
ACCENT_ORANGE = "#e67e22"  # Highlight Orange/Coral
NEUTRAL_DARK = "#2c3e50"   # Charcoal
NEUTRAL_LIGHT = "#f8f9fa"  # Off-white
ATTRITION_RED = "#d9534f"  # Soft Red
ACTIVE_GREEN = "#2ecc71"   # Soft Green

COLOR_PALETTE = [PRIMARY_BLUE, SECONDARY_BLUE, LIGHT_BLUE, ACCENT_ORANGE, NEUTRAL_DARK]

def clean_data(raw_path):
    print("--- 1. Data Cleaning Phase ---")
    if not os.path.exists(raw_path):
        raise FileNotFoundError(f"Raw data file not found at: {raw_path}")
        
    df = pd.read_csv(raw_path)
    initial_rows = len(df)
    print(f"Loaded raw dataset: {initial_rows} rows, {len(df.columns)} columns.")
    
    # A. Remove duplicate records
    df_no_dups = df.drop_duplicates()
    dups_removed = initial_rows - len(df_no_dups)
    print(f"Removed {dups_removed} duplicate records.")
    df = df_no_dups.copy()
    
    # B. Standardize text values (Casing, trimming whitespace)
    # Department
    df['Department'] = df['Department'].astype(str).str.strip().str.upper()
    df['Department'] = df['Department'].replace({
        'IT': 'IT', 'IT ': 'IT', 'IT  ': 'IT', 'It': 'IT',
        'SALES': 'Sales', ' SALES': 'Sales', ' SALES ': 'Sales',
        'HR': 'HR', 'HR ': 'HR', 'Hr': 'HR',
        'MARKETING': 'Marketing', 'FINANCE': 'Finance', 'OPERATIONS': 'Operations'
    })
    
    # Gender
    df['Gender'] = df['Gender'].astype(str).str.strip().str.lower()
    df['Gender'] = df['Gender'].map({
        'male': 'Male', 'female': 'Female', 'other': 'Non-binary', 'non-binary': 'Non-binary',
        'm': 'Male', 'f': 'Female'
    }).fillna('Male')
    
    # Education
    df['Education'] = df['Education'].astype(str).str.strip().str.lower()
    df['Education'] = df['Education'].map({
        "bachelor's": "Bachelor's", 'bachelors': "Bachelor's",
        "master's": "Master's", 'masters': "Master's",
        'phd': 'PhD', 'high school': 'High School'
    }).fillna("Bachelor's")
    
    # Job Role
    df['Job_Role'] = df['Job_Role'].astype(str).str.strip().str.title()
    
    # Overtime
    df['Overtime'] = df['Overtime'].astype(str).str.strip().str.upper()
    df['Overtime'] = df['Overtime'].map({'YES': 'Yes', 'NO': 'No', '1': 'Yes', '0': 'No'}).fillna('No')
    
    # Attrition
    df['Attrition'] = df['Attrition'].astype(str).str.strip().str.capitalize()
    df['Attrition'] = df['Attrition'].map({'Yes': 'Yes', 'No': 'No'}).fillna('No')
    
    # Promotion
    df['Promotion'] = df['Promotion'].astype(str).str.strip().str.upper()
    df['Promotion'] = df['Promotion'].map({
        'YES': 'Yes', 'NO': 'No', '1': 'Yes', '0': 'No',
        '1.0': 'Yes', '0.0': 'No', 'TRUE': 'Yes', 'FALSE': 'No'
    }).fillna('No')
    
    # Marital Status
    df['Marital_Status'] = df['Marital_Status'].astype(str).str.strip().str.capitalize()
    df['Marital_Status'] = df['Marital_Status'].map({
        'Single': 'Single', 'Married': 'Married', 'Divorced': 'Divorced'
    }).fillna('Single')

    # C. Format dates properly
    df['Hire_Date'] = pd.to_datetime(df['Hire_Date'], errors='coerce', format='mixed')
    nat_count = df['Hire_Date'].isna().sum()
    if nat_count > 0:
        # Impute NaT with a median date or standard date
        median_date = df['Hire_Date'].dropna().iloc[len(df['Hire_Date'].dropna()) // 2]
        df['Hire_Date'] = df['Hire_Date'].fillna(median_date)
        print(f"Imputed {nat_count} missing Hire_Dates with median date: {median_date.strftime('%Y-%m-%d')}")
    
    # D. Handle missing values for numerical features
    # Impute missing Experience with the median experience for that Job Role
    exp_missing = df['Experience'].isna().sum()
    if exp_missing > 0:
        df['Experience'] = df.groupby('Job_Role')['Experience'].transform(lambda x: x.fillna(x.median()))
        print(f"Imputed {exp_missing} missing Experience values using Job_Role median.")
        
    # Impute missing Salary with the median salary for that Job Role
    sal_missing = df['Salary'].isna().sum()
    if sal_missing > 0:
        df['Salary'] = df.groupby('Job_Role')['Salary'].transform(lambda x: x.fillna(x.median()))
        print(f"Imputed {sal_missing} missing Salary values using Job_Role median.")

    # Impute Job_Satisfaction with column median (rounded to int)
    sat_missing = df['Job_Satisfaction'].isna().sum()
    if sat_missing > 0:
        satisfaction_median = int(df['Job_Satisfaction'].dropna().median())
        df['Job_Satisfaction'] = df['Job_Satisfaction'].fillna(satisfaction_median)
        print(f"Imputed {sat_missing} missing Job_Satisfaction values with median: {satisfaction_median}")

    # E. Remove invalid salary and experience values
    # Valid Salary: > 0 and < 1,000,000
    rows_before_salary_clean = len(df)
    df = df[(df['Salary'] > 0) & (df['Salary'] < 1000000)]
    salary_removed = rows_before_salary_clean - len(df)
    print(f"Removed {salary_removed} rows with invalid/outlier salaries (e.g. negative or multi-million).")
    
    # Valid Experience: >= 0 and Experience <= Age - 15 (Assume minimum start age is 15)
    rows_before_exp_clean = len(df)
    df = df[(df['Experience'] >= 0) & (df['Experience'] <= (df['Age'] - 15))]
    exp_removed = rows_before_exp_clean - len(df)
    print(f"Removed {exp_removed} rows with invalid Experience (negative or exceeding logical limit age - 15).")
    
    print(f"Data cleaning finished. Final shape: {df.shape}")
    return df

def feature_engineering(df):
    print("\n--- 2. Feature Engineering Phase ---")
    # A. Age Groups
    age_bins = [0, 29, 39, 49, 100]
    age_labels = ['< 30', '30-39', '40-49', '50+']
    df['Age_Group'] = pd.cut(df['Age'], bins=age_bins, labels=age_labels)
    
    # B. Experience Level
    exp_bins = [-1, 2, 5, 10, 100]
    exp_labels = ['0-2 Years (Entry)', '3-5 Years (Mid)', '6-10 Years (Senior)', '10+ Years (Lead)']
    df['Experience_Level'] = pd.cut(df['Experience'], bins=exp_bins, labels=exp_labels)
    
    # C. Salary Band
    sal_bins = [0, 50000, 75000, 100000, 10000000]
    sal_labels = ['< 50K', '50K-75K', '75K-100K', '100K+']
    df['Salary_Band'] = pd.cut(df['Salary'], bins=sal_bins, labels=sal_labels)
    
    # D. Tenure (Years) based on a reference date of 2026-06-30
    ref_date = pd.to_datetime('2026-06-30')
    df['Tenure_Years'] = ((ref_date - df['Hire_Date']).dt.days / 365.25).round(1)
    
    # E. Hire Year and Month
    df['Hire_Year'] = df['Hire_Date'].dt.year
    df['Hire_Month'] = df['Hire_Date'].dt.month
    df['Hire_Year_Month'] = df['Hire_Date'].dt.to_period('M')
    
    print("Feature engineering completed. Added features: Age_Group, Experience_Level, Salary_Band, Tenure_Years, Hire_Year, Hire_Month.")
    return df

def calculate_kpis(df):
    print("\n--- 3. Key Performance Indicators (KPIs) ---")
    total_employees = len(df)
    attrition_yes = df[df['Attrition'] == 'Yes']
    attrition_count = len(attrition_yes)
    active_employees = total_employees - attrition_count
    attrition_rate = (attrition_count / total_employees) * 100
    
    avg_salary = df['Salary'].mean()
    avg_experience = df['Experience'].mean()
    avg_perf = df['Performance_Rating'].mean()
    avg_satisfaction = df['Job_Satisfaction'].mean()
    avg_training = df['Training_Hours'].mean()
    
    promoted_count = len(df[df['Promotion'] == 'Yes'])
    promotion_rate = (promoted_count / total_employees) * 100
    
    print(f"Total Employees: {total_employees}")
    print(f"Active Employees: {active_employees}")
    print(f"Attrition Count: {attrition_count}")
    print(f"Attrition Rate (%): {attrition_rate:.2f}%")
    print(f"Average Salary: ${avg_salary:,.2f}")
    print(f"Average Experience: {avg_experience:.1f} years")
    print(f"Average Performance Rating: {avg_perf:.2f}/5.0")
    print(f"Average Job Satisfaction: {avg_satisfaction:.2f}/5.0")
    print(f"Average Training Hours: {avg_training:.1f} hours")
    print(f"Promotion Rate (%): {promotion_rate:.2f}%")
    
    # Return KPI dictionary for documentation use
    return {
        "Total Employees": total_employees,
        "Active Employees": active_employees,
        "Attrition Count": attrition_count,
        "Attrition Rate (%)": attrition_rate,
        "Average Salary": avg_salary,
        "Average Experience": avg_experience,
        "Average Performance Rating": avg_perf,
        "Average Job Satisfaction": avg_satisfaction,
        "Average Training Hours": avg_training,
        "Promotion Rate (%)": promotion_rate
    }

def generate_visualizations(df, output_dir):
    print("\n--- 4. Exploratory Data Analysis & Visualizations ---")
    os.makedirs(output_dir, exist_ok=True)
    
    # 01. Employee Distribution by Department (Bar Chart)
    plt.figure(figsize=(8, 5))
    dept_counts = df['Department'].value_counts()
    ax = sns.barplot(x=dept_counts.index, y=dept_counts.values, palette="Blues_d")
    plt.title("Employee Distribution by Department", pad=15)
    plt.ylabel("Number of Employees")
    plt.xlabel("Department")
    # Annotate bars
    for p in ax.patches:
        ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height() - 15),
                    ha='center', va='center', color='white', fontweight='bold', xytext=(0, 0), textcoords='offset points')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "01_employee_dept.png"), dpi=150)
    plt.close()

    # 02. Gender Distribution (Donut Chart)
    plt.figure(figsize=(6, 6))
    gender_counts = df['Gender'].value_counts()
    colors = [PRIMARY_BLUE, SECONDARY_BLUE, LIGHT_BLUE]
    plt.pie(gender_counts.values, labels=gender_counts.index, autopct='%1.1f%%', startangle=90, 
            colors=colors[:len(gender_counts)], wedgeprops=dict(width=0.4, edgecolor='w'))
    plt.title("Gender Diversity Distribution", pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "02_gender_dist.png"), dpi=150)
    plt.close()

    # 03. Age Distribution (Histogram/KDE)
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Age'], kde=True, color=SECONDARY_BLUE, bins=15)
    plt.axvline(df['Age'].mean(), color=PRIMARY_BLUE, linestyle='--', linewidth=2, label=f"Mean: {df['Age'].mean():.1f}")
    plt.axvline(df['Age'].median(), color=ACCENT_ORANGE, linestyle='-', linewidth=2, label=f"Median: {df['Age'].median():.1f}")
    plt.title("Workforce Age Distribution", pad=15)
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "03_age_dist.png"), dpi=150)
    plt.close()

    # 04. Salary Distribution (Histogram/KDE)
    plt.figure(figsize=(8, 5))
    sns.histplot(df['Salary'], kde=True, color=PRIMARY_BLUE, bins=15)
    plt.axvline(df['Salary'].mean(), color=SECONDARY_BLUE, linestyle='--', linewidth=2, label=f"Mean: ${df['Salary'].mean():,.0f}")
    plt.axvline(df['Salary'].median(), color=ACCENT_ORANGE, linestyle='-', linewidth=2, label=f"Median: ${df['Salary'].median():,.0f}")
    plt.title("Salary Distribution across Workforce", pad=15)
    plt.xlabel("Salary ($)")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "04_salary_dist.png"), dpi=150)
    plt.close()

    # 05. Attrition by Department (Stacked Column Chart)
    plt.figure(figsize=(9, 5))
    attr_dept = pd.crosstab(df['Department'], df['Attrition'], normalize='index') * 100
    # Stacked chart
    ax = attr_dept.plot(kind='bar', stacked=True, color=[ACTIVE_GREEN, ATTRITION_RED], figsize=(9, 5))
    plt.title("Attrition Rate (%) by Department", pad=15)
    plt.ylabel("Percentage (%)")
    plt.xlabel("Department")
    plt.xticks(rotation=0)
    plt.legend(title="Attrition", labels=["Active (No)", "Left (Yes)"])
    # Annotate percentage on bars
    for p in ax.patches:
        width = p.get_width()
        height = p.get_height()
        x, y = p.get_xy() 
        if height > 5: # Only label if height is visible
            ax.annotate(f'{height:.1f}%', (x + width/2, y + height/2), ha='center', va='center', color='white', fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "05_attrition_analysis.png"), dpi=150)
    plt.close()

    # 06. Performance Rating & Job Satisfaction (Job Satisfaction Donut & Perf Rating Bar)
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    # Perf Rating Distribution (Histogram/Bar Chart)
    perf_counts = df['Performance_Rating'].value_counts().sort_index()
    sns.barplot(x=perf_counts.index, y=perf_counts.values, ax=axes[0], palette="Blues_d")
    axes[0].set_title("Performance Rating Distribution")
    axes[0].set_xlabel("Rating Score (1-5)")
    axes[0].set_ylabel("Employee Count")
    for p in axes[0].patches:
        axes[0].annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height() - 10),
                         ha='center', va='center', color='white', fontweight='bold')

    # Job Satisfaction Distribution (Pie/Donut Chart)
    sat_counts = df['Job_Satisfaction'].value_counts().sort_index()
    axes[1].pie(sat_counts.values, labels=[f"Sat {i}" for i in sat_counts.index], autopct='%1.1f%%', 
                startangle=90, colors=sns.color_palette("Blues", len(sat_counts)), wedgeprops=dict(width=0.4, edgecolor='w'))
    axes[1].set_title("Job Satisfaction Distribution")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "06_perf_satisfaction.png"), dpi=150)
    plt.close()

    # 07. Overtime vs Attrition (Stacked Bar Chart)
    plt.figure(figsize=(8, 5))
    ot_attr = pd.crosstab(df['Overtime'], df['Attrition'])
    ax = ot_attr.plot(kind='bar', stacked=True, color=[PRIMARY_BLUE, ATTRITION_RED], figsize=(8, 5))
    plt.title("Overtime vs Attrition Count", pad=15)
    plt.ylabel("Employee Count")
    plt.xlabel("Required Overtime")
    plt.xticks(rotation=0)
    plt.legend(title="Attrition", labels=["Stayed (No)", "Left (Yes)"])
    # Annotate counts
    for p in ax.patches:
        width = p.get_width()
        height = p.get_height()
        x, y = p.get_xy()
        if height > 10:
            ax.annotate(f'{int(height)}', (x + width/2, y + height/2), ha='center', va='center', color='white', fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "07_overtime_attrition.png"), dpi=150)
    plt.close()

    # 08. Experience vs Salary (Scatter Plot)
    plt.figure(figsize=(9, 5.5))
    sns.scatterplot(data=df, x="Experience", y="Salary", hue="Department", palette="tab10", alpha=0.7)
    # Fit line of best fit (overall)
    m, b = np.polyfit(df['Experience'], df['Salary'], 1)
    plt.plot(df['Experience'], m*df['Experience'] + b, color=NEUTRAL_DARK, linestyle='--', linewidth=2, 
             label=f'Trend: Salary = {m:.0f} * Exp + {b:.0f}')
    plt.title("Experience vs Salary Relationship", pad=15)
    plt.xlabel("Years of Experience")
    plt.ylabel("Salary ($)")
    plt.legend(bbox_to_anchor=(1.02, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "08_experience_salary.png"), dpi=150)
    plt.close()

    # 09. Hiring Trend (Monthly Hiring Trend - Line Chart)
    plt.figure(figsize=(10, 5))
    # Aggregate by hire year
    yearly_hiring = df.groupby('Hire_Year').size()
    sns.lineplot(x=yearly_hiring.index, y=yearly_hiring.values, color=PRIMARY_BLUE, marker='o', linewidth=2.5)
    # Label values
    for x, y in zip(yearly_hiring.index, yearly_hiring.values):
        plt.annotate(f'{y}', (x, y), textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold', color=PRIMARY_BLUE)
    plt.title("Yearly Hiring Trends (2016 - 2026)", pad=15)
    plt.xlabel("Hire Year")
    plt.ylabel("New Hires Count")
    plt.xticks(yearly_hiring.index)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "09_hiring_trends.png"), dpi=150)
    plt.close()

    # 10. Promotion Analysis by Department (Bar Chart)
    plt.figure(figsize=(9, 5))
    promo_dept = df[df['Promotion'] == 'Yes'].groupby('Department').size()
    # Normalize to get rate (%)
    total_dept = df.groupby('Department').size()
    promo_rate_dept = (promo_dept / total_dept * 100).fillna(0).sort_values(ascending=False)
    
    ax = sns.barplot(x=promo_rate_dept.index, y=promo_rate_dept.values, palette="Blues_r")
    plt.title("Promotion Rate (%) by Department (Last Year)", pad=15)
    plt.ylabel("Promotion Rate (%)")
    plt.xlabel("Department")
    for p in ax.patches:
        ax.annotate(f'{p.get_height():.1f}%', (p.get_x() + p.get_width() / 2., p.get_height() + 0.5),
                    ha='center', va='center', color=NEUTRAL_DARK, fontweight='bold', xytext=(0, 0), textcoords='offset points')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "10_promotion_analysis.png"), dpi=150)
    plt.close()

    # 11. Correlation Heatmap
    plt.figure(figsize=(8, 6))
    # Select numeric fields, map binary fields
    numeric_cols = ['Age', 'Experience', 'Salary', 'Performance_Rating', 'Job_Satisfaction', 'Work_Life_Balance', 'Training_Hours']
    corr_df = df[numeric_cols].copy()
    
    # Map Yes/No fields to 1/0 for correlation analysis
    corr_df['Attrition_Numeric'] = df['Attrition'].map({'Yes': 1, 'No': 0})
    corr_df['Overtime_Numeric'] = df['Overtime'].map({'Yes': 1, 'No': 0})
    corr_df['Promotion_Numeric'] = df['Promotion'].map({'Yes': 1, 'No': 0})
    
    corr_matrix = corr_df.corr()
    
    sns.heatmap(corr_matrix, annot=True, cmap="Blues", fmt=".2f", linewidths=0.5, square=True, cbar_kws={"shrink": .8})
    plt.title("HR Numerical Features Correlation Matrix", pad=15)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "11_correlation_heatmap.png"), dpi=150)
    plt.close()

    # 12. Department-wise Salary Comparison (Box Plot)
    plt.figure(figsize=(9, 5))
    sns.boxplot(data=df, x="Department", y="Salary", palette="Blues")
    plt.title("Salary Distribution by Department", pad=15)
    plt.xlabel("Department")
    plt.ylabel("Salary ($)")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "12_dept_salary_box.png"), dpi=150)
    plt.close()
    
    print(f"Generated 12 EDA plots and saved to: {output_dir}")

def main():
    base_dir = os.path.dirname(os.path.dirname(__file__))
    raw_data_path = os.path.join(base_dir, "data", "hr_data_raw.csv")
    cleaned_data_path = os.path.join(base_dir, "data", "hr_data_cleaned.csv")
    vis_dir = os.path.join(base_dir, "visualizations")
    
    # Run the Pipeline
    df_cleaned = clean_data(raw_data_path)
    df_engineered = feature_engineering(df_cleaned)
    kpis = calculate_kpis(df_engineered)
    generate_visualizations(df_engineered, vis_dir)
    
    # Export clean dataset
    df_engineered.to_csv(cleaned_data_path, index=False)
    print(f"\nSuccessfully exported cleaned dataset to: {cleaned_data_path}")

if __name__ == "__main__":
    main()
