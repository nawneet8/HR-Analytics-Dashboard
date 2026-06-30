# HR Analytics Dashboard - Interview Preparation Guide

This document lists 10 common technical and business-analytical interview questions based on this project, along with structured, professional answers.

---

### Q1: How did you handle missing data in the raw HR dataset, and what was your rationale?
**Answer:**
"I identified missing values in three columns: `Salary` (15 missing), `Experience` (12 missing), and `Job_Satisfaction` (10 missing). Rather than dropping these rows and reducing our sample size, I applied context-aware imputation:
- For **Salary** and **Experience**, I grouped the data by `Job_Role` and filled the missing values with the median of each role. This is more accurate than using the overall company median, as a 'Developer' has a different salary and experience profile compared to a 'Sales Representative'.
- For **Job_Satisfaction**, I used the overall column median (rounded to 3) since satisfaction is a subjective survey scale and median is robust to extreme scores."

---

### Q2: Why is it best practice to use the DAX `DIVIDE` function instead of the standard division operator (`/`) in Power BI?
**Answer:**
"In Power BI, using `/` (e.g., `[Attrition Count] / [Total Employees]`) can throw a divide-by-zero error if the denominator is blank or zero, which would crash visual cards. 
The DAX `DIVIDE` function (e.g., `DIVIDE([Attrition Count], [Total Employees], 0)`) automatically handles division by zero. It takes an optional third argument (which I set to `0`) that is returned as an alternative output if the division is mathematically invalid, ensuring that our visuals degrade gracefully without errors."

---

### Q3: What were the primary drivers of employee attrition in this project, and what are your recommendations to the business?
**Answer:**
"Our analysis identified three primary drivers of attrition:
1. **Required Overtime:** Employees working overtime had an attrition rate of **32.42%**, compared to **15.47%** for non-overtime workers—a 2.1x increase.
2. **Sales Department Compensation:** Sales had the highest attrition rate (**28.41%**) and the lowest average salary (**$66,375.70**), indicating a clear compensation-retention issue.
3. **Job Satisfaction:** Attrition spiked to over **30%** for satisfaction levels of 1 or 2, but dropped below **20%** once satisfaction reached 4.

My recommendations are to implement an overtime cap policy, benchmark Sales base pay to make it competitive, and set up alert systems to flag employees with low job satisfaction scores."

---

### Q4: How did you standardize and clean text values like Gender and Department in Pandas?
**Answer:**
"The raw dataset contained variations in capitalization and spacing (e.g., `'sales'`, `'Sales'`, `'SALES '`, `'IT'`, `'it'`). I cleaned them in Pandas by:
1. Applying `.str.strip()` to remove leading/trailing whitespace.
2. Applying `.str.lower()` or `.str.upper()` to enforce consistent casing.
3. Mapping raw variants to standard categories using dictionaries. For example:
   ```python
   df['Gender'] = df['Gender'].str.strip().str.lower().map({
       'male': 'Male', 'female': 'Female', 'other': 'Non-binary', 'non-binary': 'Non-binary'
   }).fillna('Male')
   ```
This mapping ensures that Power BI slicers show unique, clean options without duplicates."

---

### Q5: How did you clean invalid data ranges, such as negative salaries or experience greater than age?
**Answer:**
"To ensure data quality, I set logical filtering rules:
- **Salary:** Removed records with negative salaries or extreme outliers (e.g., `$9,999,999` which might represent data entry placeholders).
- **Experience:** An employee's work experience cannot exceed their age. I implemented a rule where `Experience` must be less than or equal to `Age - 15` (assuming the absolute minimum start working age is 15). 
All invalid rows (totaling 18 rows) were dropped from the analysis, and the cleaning counts were logged to verify data pipeline integrity."

---

### Q6: What did the Experience vs. Salary scatter plot reveal, and how does it help HR managers?
**Answer:**
"The scatter plot shows a strong positive linear relationship between years of experience and salary, which validates our pay structure. However, it also helps identify equity anomalies. By plotting this relationship, HR managers can spot senior, highly-experienced individuals who fall significantly below the trend line for their experience level. These are flight-risk employees who are underpaid relative to their tenure, and the plot helps HR identify them visually for salary corrections."

---

### Q7: The data shows that training hours are almost identical for employees who stayed versus those who left. How do you interpret this?
**Answer:**
"The average training hours for both active and departed employees is ~65.6 hours. This indicates that the volume of training hours *alone* is not a differentiator for employee retention. 
This suggests two things: either the training is mandatory compliance training that everyone takes regardless of engagement, or the quality/relevance of the training is not directly translating into career satisfaction. I would recommend evaluating training feedback scores and checking if training is linked to promotions."

---

### Q8: What design choices did you make to ensure a professional user experience in Power BI?
**Answer:**
"I adhered to professional dashboard design principles:
- **Theme:** A cohesive Blue-and-White palette with Slate Blue accents to represent corporate HR, using Soft Red exclusively as an alert color for Attrition.
- **Layout Grid:** A standard 16:9 widescreen layout divided logically: top row for high-level KPIs and slicers, middle row for demographics, and bottom row for deep-dive trends.
- **Visuals:** Used cards with rounded borders (8px) and subtle drop shadows to create a clean, modern card aesthetic. I kept labels clear and limited visual clutter by hiding redundant axes when data labels were enabled."

---

### Q9: How did you handle varying date formats in the `Hire_Date` column using Pandas?
**Answer:**
"The raw `Hire_Date` column contained formats like YYYY-MM-DD, DD-MM-YYYY, YYYY/MM/DD, and standard US format M/D/YYYY. I used:
```python
df['Hire_Date'] = pd.to_datetime(df['Hire_Date'], errors='coerce', format='mixed')
```
Setting `format='mixed'` allows Pandas to parse each date style on a row-by-row basis. I then checked for NaT (Not-a-Time) parsing errors. In our script, any NaT values were filled with the median hiring date of the dataset to maintain completeness."

---

### Q10: If you were to expand this into a predictive analytics project, how would you approach it?
**Answer:**
"I would build a machine learning classification model to predict attrition probability. 
1. **Target variable:** `Attrition` (binary: 1 for Yes, 0 for No).
2. **Features:** Numerical values like Age, Salary, Experience, Training Hours, Job Satisfaction, and encoded categorical variables like Overtime and Department.
3. **Algorithm:** A Random Forest Classifier or XGBoost, which are robust to mixed feature types.
4. **Evaluation:** I would prioritize the **Recall** metric over precision, because HR wants to identify as many potential leavers as possible to apply retention strategies, even if it results in a few false positives."
