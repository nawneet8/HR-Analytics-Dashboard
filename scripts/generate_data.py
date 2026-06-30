import os
import random
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_raw_data(output_path, num_records=1250):
    np.random.seed(42)
    random.seed(42)
    
    # 1. Names pool
    first_names = ["John", "Jane", "Michael", "Emily", "David", "Sarah", "James", "Jessica", "Robert", "Karen",
                   "William", "Lisa", "Joseph", "Nancy", "Thomas", "Betty", "Charles", "Sandra", "Daniel", "Ashley",
                   "Matthew", "Dorothy", "Anthony", "Donna", "Mark", "Emily", "Donald", "Michelle", "Steven", "Laura",
                   "Paul", "Amanda", "Andrew", "Helen", "Joshua", "Debra", "Kenneth", "Stephanie", "Kevin", "Rebecca"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
                  "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
                  "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
                  "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores"]
    
    # Departments & Roles
    dept_roles = {
        "IT": ["Developer", "Systems Analyst", "QA Engineer", "IT Manager"],
        "HR": ["HR Specialist", "HR Generalist", "HR Manager"],
        "Sales": ["Sales Executive", "Sales Representative", "Sales Manager"],
        "Marketing": ["Marketing Specialist", "Marketing Coordinator", "Marketing Manager"],
        "Finance": ["Financial Analyst", "Accountant", "Finance Manager"],
        "Operations": ["Operations Coordinator", "Operations Analyst", "Operations Manager"]
    }
    
    departments = list(dept_roles.keys())
    genders_pool = ["Male", "Female", "Non-binary", "male", "female", "FEMALE", "MALE", "Other", "other"]
    education_pool = ["Bachelor's", "Master's", "PhD", "High School", "bachelors", "masters", "phd", "Bachelors", "Masters"]
    marital_pool = ["Single", "Married", "Divorced", "single", "married", "divorced"]
    overtime_pool = ["Yes", "No", "yes", "no", "YES", "NO"]
    promotion_pool = ["Yes", "No", "yes", "no", "1", "0", 1, 0]
    
    data = []
    
    # Generate records
    for i in range(1, num_records + 1):
        emp_id = f"EMP{i:04d}"
        first = random.choice(first_names)
        last = random.choice(last_names)
        name = f"{first} {last}"
        
        # Age and Experience
        age = int(np.random.randint(20, 61))
        # logical experience
        max_exp = age - 18
        if max_exp < 0:
            max_exp = 0
        experience = int(np.random.randint(0, max_exp + 1)) if max_exp > 0 else 0
        
        # Gender
        gender = random.choice(genders_pool)
        
        # Department & Role
        dept = random.choice(departments)
        role = random.choice(dept_roles[dept])
        
        # Inconsistent text casing/spaces for some departments
        if random.random() < 0.15:
            if dept == "IT":
                dept = random.choice(["it", "  IT  ", "It"])
            elif dept == "Sales":
                dept = random.choice(["sales", "SALES", " Sales "])
            elif dept == "HR":
                dept = random.choice(["hr", "HR ", "Hr"])
                
        # Education
        education = random.choice(education_pool)
        
        # Salary - dependent on role and experience
        base_salary = 40000
        if "Manager" in role:
            base_salary = 95000 + (experience * 1500)
        elif "Specialist" in role or "Analyst" in role or "Developer" in role:
            base_salary = 60000 + (experience * 1200)
        else:
            base_salary = 38000 + (experience * 800)
        
        salary = int(base_salary + np.random.normal(0, 5000))
        # Ensure minimum salary
        salary = max(salary, 30000)
        
        # Performance, Satisfaction, WLB (1-5 scales)
        # Higher satisfaction/WLB leads to lower attrition
        perf_rating = int(np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.15, 0.50, 0.20, 0.10]))
        job_sat = int(np.random.choice([1, 2, 3, 4, 5], p=[0.10, 0.15, 0.30, 0.30, 0.15]))
        wlb = int(np.random.choice([1, 2, 3, 4, 5], p=[0.08, 0.17, 0.35, 0.25, 0.15]))
        
        # Overtime
        ot = random.choice(overtime_pool)
        ot_clean = str(ot).strip().upper()
        has_ot = ot_clean in ["YES", "1", "TRUE"]
        
        # Attrition probability model
        # Base probability
        attr_prob = 0.08
        if has_ot:
            attr_prob += 0.15 # Overtime increases attrition
        if job_sat <= 2:
            attr_prob += 0.12 # Low job satisfaction increases attrition
        if wlb <= 2:
            attr_prob += 0.08 # Low WLB increases attrition
        if experience < 3:
            attr_prob += 0.07 # New hires are more likely to leave
        if salary < 50000:
            attr_prob += 0.05 # Lower salary increases attrition
            
        attr_prob = min(max(attr_prob, 0.02), 0.85) # Bound it
        
        attrition = "Yes" if random.random() < attr_prob else "No"
        
        # Inconsistent capitalization for attrition
        if random.random() < 0.1:
            attrition = attrition.lower()
            
        marital = random.choice(marital_pool)
        
        # Hire Date (within last 10 years: 2016 to mid 2026)
        start_date = datetime(2016, 1, 1)
        end_date = datetime(2026, 6, 30)
        delta_days = (end_date - start_date).days
        random_days = random.randint(0, delta_days)
        hire_dt = start_date + timedelta(days=random_days)
        
        # Format Hire Date in inconsistent formats
        date_format_choice = random.choice(["YYYY-MM-DD", "DD-MM-YYYY", "YYYY/MM/DD", "M/D/YYYY"])
        if date_format_choice == "YYYY-MM-DD":
            hire_date_str = hire_dt.strftime("%Y-%m-%d")
        elif date_format_choice == "DD-MM-YYYY":
            hire_date_str = hire_dt.strftime("%d-%m-%Y")
        elif date_format_choice == "YYYY/MM/DD":
            hire_date_str = hire_dt.strftime("%Y/%m/%d")
        else:
            hire_date_str = f"{hire_dt.month}/{hire_dt.day}/{hire_dt.year}"
            
        # Training Hours (10 to 120 hours)
        training_hours = int(np.random.randint(10, 121))
        
        # Promotion
        promo = random.choice(promotion_pool)
        
        data.append({
            "Employee_ID": emp_id,
            "Employee_Name": name,
            "Age": age,
            "Gender": gender,
            "Department": dept,
            "Job_Role": role,
            "Education": education,
            "Experience": experience,
            "Salary": salary,
            "Performance_Rating": perf_rating,
            "Job_Satisfaction": job_sat,
            "Work_Life_Balance": wlb,
            "Overtime": ot,
            "Attrition": attrition,
            "Marital_Status": marital,
            "Hire_Date": hire_date_str,
            "Training_Hours": training_hours,
            "Promotion": promo
        })

    df = pd.DataFrame(data)

    # --- INJECT ANOMALIES & DIRTINESS ---
    
    # 1. Duplicates (Duplicate ~25 rows completely)
    dup_indices = np.random.choice(df.index, size=25, replace=False)
    dup_df = df.iloc[dup_indices].copy()
    df = pd.concat([df, dup_df], ignore_index=True)
    
    # 2. Missing values (NaN)
    # Salary: 15 missing values
    sal_missing_indices = np.random.choice(df.index, size=15, replace=False)
    df.loc[sal_missing_indices, "Salary"] = np.nan
    
    # Experience: 12 missing values
    exp_missing_indices = np.random.choice(df.index, size=12, replace=False)
    df.loc[exp_missing_indices, "Experience"] = np.nan
    
    # Job_Satisfaction: 10 missing values
    sat_missing_indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[sat_missing_indices, "Job_Satisfaction"] = np.nan
    
    # 3. Invalid/Outlier values
    # Negative salary (5 rows)
    neg_sal_indices = np.random.choice(df.index, size=5, replace=False)
    df.loc[neg_sal_indices, "Salary"] = -45000
    
    # Huge salary outlier (2 rows) - e.g., 999999 or -999
    outlier_sal_indices = np.random.choice(df.index, size=2, replace=False)
    df.loc[outlier_sal_indices, "Salary"] = 9999999
    
    # Invalid Experience: experience > age - 18 (10 rows)
    bad_exp_indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[bad_exp_indices, "Experience"] = df.loc[bad_exp_indices, "Age"] + 5
    
    # Negative experience (3 rows)
    neg_exp_indices = np.random.choice(df.index, size=3, replace=False)
    df.loc[neg_exp_indices, "Experience"] = -3
    
    # Shuffling the dataset to make duplicates and issues non-contiguous
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save raw CSV
    df.to_csv(output_path, index=False)
    print(f"Generated raw dataset with {len(df)} records (including duplicates and anomalies) at: {output_path}")

if __name__ == "__main__":
    output_csv = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "hr_data_raw.csv")
    generate_raw_data(output_csv)
