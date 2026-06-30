# HR Analytics Executive Dashboard

An end-to-end Data Analytics and Business Intelligence project. This project includes synthetic data generation with typical real-world data issues, a data cleaning and exploratory data analysis (EDA) pipeline in Python, and layout instructions with custom DAX measures for a modern Power BI dashboard.

## 📊 Business Key Performance Indicators (KPIs)

Based on the processed dataset, the organization displays the following key metrics:

*   **Total Employees:** `1,234`
*   **Active Headcount:** `938`
*   **Attrition Count:** `296`
*   **Attrition Rate:** `23.99%`
*   **Average Annual Salary:** `$75,451.16`
*   **Average Experience:** `11.1 years`
*   **Average Performance Rating:** `3.14 / 5.0`
*   **Average Job Satisfaction:** `3.28 / 5.0`
*   **Average Training Hours:** `65.6 hours`
*   **Promotion Rate:** `46.43%`

---

## 📁 Repository Structure

```
HR Analytics Dashboard/
│
├── data/
│   ├── hr_data_raw.csv           # Raw generated dataset (with duplicates & anomalies)
│   └── hr_data_cleaned.csv       # Cleaned dataset ready for Power BI import
│
├── scripts/
│   ├── generate_data.py          # Python script to generate the synthetic raw dataset
│   └── hr_analysis.py            # Data cleaning, feature engineering, and EDA pipeline
│
├── app.py                        # Interactive Streamlit dashboard (Python Web App)
│
├── visualizations/               # Saved PNG charts from EDA
│   ├── 01_employee_dept.png      # Employees by department
│   ├── 02_gender_dist.png        # Gender diversity distribution donut
│   ├── 03_age_dist.png           # Workforce age distribution histogram
│   ├── 04_salary_dist.png        # Salary distribution histogram
│   ├── 05_attrition_analysis.png # Stacked column chart of attrition by department
│   ├── 06_perf_satisfaction.png  # Performance ratings & satisfaction donut
│   ├── 07_overtime_attrition.png # Overtime requirements vs attrition stacked bar
│   ├── 08_experience_salary.png  # Scatter plot of experience vs salary with trendline
│   ├── 09_hiring_trends.png      # Annual hiring line chart
│   ├── 10_promotion_analysis.png # Promotion rate by department
│   ├── 11_correlation_heatmap.png# Heatmap showing correlations between variables
│   └── 12_dept_salary_box.png    # Box plot showing salary distributions by department
│
├── documents/
│   ├── business_insights.md      # Actionable HR insights report (15 insights)
│   ├── dax_measures.md           # Copy-pasteable DAX formulas for Power BI
│   ├── powerbi_layout.md         # Widescreen 16:9 dashboard grid layout & guide
│   └── interview_questions.md    # HR Analytics interview questions & answers
│
├── requirements.txt              # Required Python libraries
└── README.md                     # Main project guide (this file)
```

---

## 🛠️ Python Pipeline Instructions

### 1. Prerequisites
Ensure you have Python 3.8+ installed on your system.

### 2. Install Dependencies
Install the required packages using pip:
```bash
pip install -r requirements.txt
```

### 3. Generate the Messy Raw Data
To simulate a real-world analytics project, generate the raw dataset which contains duplicates, missing values, incorrect types, and negative numbers:
```bash
python scripts/generate_data.py
```
This writes `data/hr_data_raw.csv` (1,275 rows).

### 4. Run the Cleaning and Analysis Pipeline
Execute the main data analysis pipeline:
```bash
python scripts/hr_analysis.py
```
This script:
1.  Cleans the raw data (removes duplicates, handles missing data, caps outliers).
2.  Performs feature engineering (creates age groups, experience levels, and tenure).
3.  Calculates and prints out organization KPIs.
4.  Generates and saves 12 high-quality visualizations into the `/visualizations/` folder.
5.  Exports the cleaned dataset to `data/hr_data_cleaned.csv` (1,234 rows) for direct Power BI import.

### 5. Run the Interactive Streamlit Web Dashboard
To launch the interactive Python-based web app version of the dashboard locally:
```bash
streamlit run app.py
```
This starts a local development server and opens the dashboard automatically in your browser at `http://localhost:8501`.

---

## 📈 Key EDA Visualizations (Samples)

Below are key visualizations generated programmatically from the Python pipeline:

*   **Experience vs Salary Relationship:** Displays a strong positive correlation, with line-of-best-fit and outliers identified for wage reviews.
*   **Overtime vs Attrition Count:** Clearly illustrates that required overtime drives attrition from 15.4% to 32.4%.
*   **Attrition Rate (%) by Department:** Highlights Sales (28.4%) and IT (27.2%) as departments with critical turnover risks.

*(Refer to the [visualizations/](visualizations/) directory to inspect all 12 plots)*

---

## 💼 Deliverables & Guides

1.  **Business Insights Report:** Check [business_insights.md](documents/business_insights.md) for 15 in-depth analytical insights and action items.
2.  **Power BI DAX Measures:** Use [dax_measures.md](documents/dax_measures.md) to copy-paste calculated measures.
3.  **Power BI Dashboard Design:** Use [powerbi_layout.md](documents/powerbi_layout.md) to build a professional 16:9 widescreen layout with rounded cards.
4.  **Interview Preparation:** Read [interview_questions.md](documents/interview_questions.md) to prepare for data analyst technical and case interviews.
