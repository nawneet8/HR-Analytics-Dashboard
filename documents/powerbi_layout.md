# Power BI Dashboard Layout & Design Guide

This guide details how to build and lay out the HR Analytics Dashboard in Power BI, using the clean, modern **Professional Slate Blue & White** theme.

## 1. Global Setup & Styling

### Canvas Settings
* **Size:** 16:9 Widescreen (Width: `1280 px`, Height: `720 px` or Width: `1600 px`, Height: `900 px` for extra canvas space).
* **Background Color:** `#F4F6F9` (Very light blue-grey) with `0%` transparency to make white visual cards pop.
* **Fonts:** `Segoe UI` (default), `Arial`, or `Roboto` for clean, professional sans-serif typography.

### Corporate Color Palette
Configure your theme colors using the following hex codes:
* **Primary (Dark Navy):** `#1F4E79` (For headers, primary metrics, dark bars)
* **Secondary (Slate Blue):** `#4A90E2` (For secondary metrics, line charts, scatter plots)
* **Light Accent (Sky Blue):** `#A1C4FD` (For secondary series, light fill)
* **Highlight Color (Orange):** `#E67E22` (For targets, trend lines, average labels)
* **Attrition/Danger (Soft Red):** `#D9534F` (For attrition data)
* **Active/Success (Soft Green):** `#2ECC71` (For active employees, staying counts)
* **Neutral Dark:** `#2C3E50` (For titles and values)
* **Card Background:** `#FFFFFF` (Solid white with rounded borders)

### Card Border Style (Modern Look)
Apply this style to all visual containers on the canvas:
1. Select visual -> Go to **Format Visual** -> **General** -> **Effects**.
2. Turn ON **Visual Border**: Color = `#E2E8F0`, **Rounded Corners** = `8 px` or `10 px`.
3. Turn ON **Shadow**: Color = Black, Offset = Bottom-Right, Size = Very Small (`1-2px` blur, `10%` opacity).

---

## 2. Dashboard Layout Grid (1600 x 900 Canvas)

The dashboard is structured into three zones: **Filters & KPIs (Top)**, **Workforce Demographics & Performance (Middle)**, and **Attrition, Salary & Hiring Trends (Bottom)**.

```
+---------------------------------------------------------------------------------------------------+
|  [LOGO]  HR ANALYTICS EXECUTIVE DASHBOARD                           [Slicers: Dept, Gender, Year] |
+---------------------------------------------------------------------------------------------------+
|  [KPI: Total]   [KPI: Active]   [KPI: Attrition]   [KPI: Attr. %]   [KPI: Avg Sal]   [KPI: Avg Exp] |
+---------------------------------------------------------------------------------------------------+
| [Dept Count] (Bar)    | [Gender Dist] (Donut)   | [Salary vs Exp] (Scatter) | [Satisfaction] (Pie)|
| Width: 28%            | Width: 22%              | Width: 32%                | Width: 18%          |
+---------------------------------------------------------------------------------------------------+
| [Attrition Dept] (Col)| [Hiring Trends] (Line)  | [Overtime vs Attr] (Bar)  | [Promotion] (Bar)   |
| Width: 28%            | Width: 32%              | Width: 22%                | Width: 18%          |
+---------------------------------------------------------------------------------------------------+
```

---

## 3. Detailed Visual Configuration

### Top Row: KPI Cards & Slicers
* **Height:** `110 px` | **Y-Position:** `100 px`
* **Card Types:** Use the **New Card Visual** (or individual standard cards).
* **Metrics to include:**
  1. **Total Employees:** Value size: `28 pt` (Bold, Dark Navy), Label: `10 pt` (Slate Grey).
  2. **Active Employees:** Value size: `28 pt` (Soft Green), Label: `10 pt`.
  3. **Attrition Count:** Value size: `28 pt` (Soft Red), Label: `10 pt`.
  4. **Attrition Rate (%):** Value size: `28 pt` (Soft Red), Label: `10 pt`.
  5. **Average Salary:** Value size: `28 pt` (Dark Navy), Label: `10 pt`.
  6. **Average Experience:** Value size: `28 pt` (Dark Navy), Label: `10 pt`.
* **Slicers (Top Right Header Row):**
  * Slicer 1: `Department` (Dropdown)
  * Slicer 2: `Gender` (Tile/Buttons)
  * Slicer 3: `Hire_Year` (Dropdown/Slider)
  * Slicer 4: `Education` (Dropdown)

---

### Middle Row: Core Demographics & Salary
* **Height:** `340 px` | **Y-Position:** `230 px`

#### Visual A: Employees by Department (Horizontal Clustered Bar Chart)
* **X-Axis:** `Total Employees` (Measure)
* **Y-Axis:** `Department`
* **Color:** Single Color (`#1F4E79`). Enable **Data Labels** on end of bars.

#### Visual B: Gender Distribution (Donut Chart)
* **Legend:** `Gender` (Male, Female, Non-binary)
* **Values:** `Total Employees`
* **Color Scheme:** Male = `#1F4E79`, Female = `#4A90E2`, Non-binary = `#A1C4FD`
* **Legend Position:** Right, wrap text. Label Style: Category + Percentage.

#### Visual C: Experience vs Salary (Scatter Plot)
* **X-Axis:** `Experience` (numerical column)
* **Y-Axis:** `Salary` (numerical column)
* **Legend (optional):** `Department` (distinguished by color)
* **Formatting:** Add a constant line or Trend Line (Format -> Trend Line -> ON) colored `#E67E22` (Orange) to show the general upward career salary trend.

#### Visual D: Job Satisfaction (Donut Chart)
* **Legend:** `Job_Satisfaction` (Scores 1 to 5)
* **Values:** `Total Employees`
* **Formatting:** Use sequential shades of Blue (from Dark Navy for sat 5 to light blue for sat 1).

---

### Bottom Row: Attrition, Promotions, and Trends
* **Height:** `340 px` | **Y-Position:** `580 px`

#### Visual E: Attrition by Department (Stacked Column Chart)
* **X-Axis:** `Department`
* **Y-Axis:** `Total Employees`
* **Legend:** `Attrition` (Yes / No)
* **Colors:** No = `#2ECC71` (Active/Green), Yes = `#D9534F` (Left/Red)
* **Title:** "Attrition Count & Status by Department"

#### Visual F: Monthly/Yearly Hiring Trend (Line Chart)
* **X-Axis:** `Hire_Year` (Use continuous scale)
* **Y-Axis:** `Total Employees`
* **Color:** `#4A90E2` (Slate Blue) with marker dots turned ON.
* **Trend Line:** Add average line to show mean annual recruitment level.

#### Visual G: Overtime vs Attrition (Stacked Horizontal Bar Chart)
* **X-Axis:** `Total Employees`
* **Y-Axis:** `Overtime` (Yes / No)
* **Legend:** `Attrition` (Yes / No)
* **Colors:** No Attrition = `#1F4E79` (Navy), Attrition = `#D9534F` (Red)
* **Insights:** Shows how the percentage of attrition increases dramatically for the Overtime 'Yes' bar.

#### Visual H: Promotion Analysis by Department (Clustered Column Chart)
* **X-Axis:** `Department`
* **Y-Axis:** `Promotion Rate (%)` (Measure)
* **Color:** `#4A90E2` (Slate Blue)
* **Title:** "Promotion Rate (%) by Business Unit"

---

## 4. Visual Interactions & Filtering
1. **Enable Cross-Filtering:** Ensure selecting a slice on the Gender donut or a bar on the Department chart cross-filters all other visuals rather than highlighting.
2. **Tooltips:** Drag additional metrics such as `Average Performance Rating` and `Average Training Hours` into the tooltips of the *Employees by Department* and *Attrition by Department* visuals to add quick context without clutter.
3. **Empty Values:** For visuals displaying averages (like Performance Rating and Training Hours), ensure card visuals show `0` or `N/A` if all data is filtered out (handled via DAX measures with custom default values).
