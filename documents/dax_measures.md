# Power BI DAX Measures Reference

This document contains copy-pasteable DAX (Data Analysis Expressions) formulas to build the key performance indicators (KPIs) and data cards in the Power BI dashboard.

## Standard & KPI Measures

### 1. Total Employees
Calculates the total headcount of employees in the organization (including active and departed).
```dax
Total Employees = COUNT('hr_data_cleaned'[Employee_ID])
```
* **Format:** Whole Number (e.g., `1,234`)

### 2. Active Employees
Calculates the current headcount of active employees who have not left the organization.
```dax
Active Employees = 
CALCULATE(
    [Total Employees],
    'hr_data_cleaned'[Attrition] = "No"
)
```
* **Format:** Whole Number (e.g., `938`)

### 3. Attrition Count
Calculates the number of employees who have left the organization.
```dax
Attrition Count = 
CALCULATE(
    [Total Employees],
    'hr_data_cleaned'[Attrition] = "Yes"
)
```
* **Format:** Whole Number (e.g., `296`)

### 4. Attrition Rate (%)
Calculates the attrition rate as a percentage of the total headcount.
```dax
Attrition Rate = 
DIVIDE(
    [Attrition Count],
    [Total Employees],
    0
)
```
* **Format:** Percentage (e.g., `23.99%`)

### 5. Average Salary
Calculates the average annual salary of employees.
```dax
Average Salary = AVERAGE('hr_data_cleaned'[Salary])
```
* **Format:** Currency (`$#,##0`, e.g., `$75,451`)

### 6. Average Experience
Calculates the average tenure/work experience in years.
```dax
Average Experience = AVERAGE('hr_data_cleaned'[Experience])
```
* **Format:** Decimal Number (1 decimal place, e.g., `11.1`)

### 7. Average Performance Rating
Calculates the average performance evaluation rating (out of 5).
```dax
Average Performance Rating = AVERAGE('hr_data_cleaned'[Performance_Rating])
```
* **Format:** Decimal Number (2 decimal places, e.g., `3.14`)

### 8. Average Job Satisfaction
Calculates the average self-reported job satisfaction score (out of 5).
```dax
Average Job Satisfaction = AVERAGE('hr_data_cleaned'[Job_Satisfaction])
```
* **Format:** Decimal Number (2 decimal places, e.g., `3.28`)

### 9. Average Training Hours
Calculates the average hours spent on training.
```dax
Average Training Hours = AVERAGE('hr_data_cleaned'[Training_Hours])
```
* **Format:** Decimal Number (1 decimal place, e.g., `65.6`)

### 10. Promotion Rate (%)
Calculates the percentage of employees promoted within the last evaluation cycle.
```dax
Promotion Rate = 
DIVIDE(
    CALCULATE([Total Employees], 'hr_data_cleaned'[Promotion] = "Yes"),
    [Total Employees],
    0
)
```
* **Format:** Percentage (e.g., `46.43%`)

---

## Dynamic KPI Conditional Formatting (Optional Helper)
To color code Attrition rate or Performance ratings in cards or table visual backgrounds, use these measures.

### Attrition Warning Color
Returns Hex codes: Green if attrition is low (<15%), Yellow if moderate (15%-25%), Red if high (>25%).
```dax
Attrition KPI Color = 
VAR Rate = [Attrition Rate]
RETURN 
    SWITCH(
        TRUE(),
        Rate < 0.15, "#2ecc71",   // Green (Healthy)
        Rate <= 0.25, "#f1c40f",  // Yellow (Caution)
        "#d9534f"                 // Red (Critical)
    )
```
