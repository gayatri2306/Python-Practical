Pandas Data Analysis and Visualization Projects
Project Overview
This project contains two Python programs based on Pandas, NumPy, and Matplotlib. It focuses on data cleaning, data manipulation, statistical analysis, and data visualization.

The project is divided into two parts:

Q5.1 – End-to-End Sales Data Cleaning & Aggregation
Q5.2 – Multi-Chart Student Performance Report
Technologies Used
Python
Pandas
NumPy
Matplotlib
VS Code
Libraries Installation
Install the required Python libraries using:

pip install pandas numpy matplotlib
Q5.1: End-to-End Sales Data Cleaning & Aggregation
Objective
To create and analyze a sales dataset using Pandas and perform data cleaning, duplicate removal, missing value handling, calculations, filtering, and grouping operations.

Dataset Description
The dataset contains 18 original sales transactions with the following columns:

Column Name	Description
Order_ID	Unique order identification
Date	Transaction date
Region	Sales region
Category	Product category
Product	Product name
Units_Sold	Number of units sold
Unit_Price	Price of one unit
Total_Sales	Total sales amount
Two duplicate rows and intentional missing values are included in the original dataset.

Operations Performed
Created a Pandas DataFrame containing sales transactions.
Added two duplicate records.
Removed duplicate rows using drop_duplicates().
Handled missing numerical values using median.
Handled missing categorical values using mode.
Converted the Date column into datetime format.
Calculated Total_Sales using Series arithmetic and index alignment.
Filtered sales records using loc[].
Selected records using iloc[].
Generated region-wise summaries using groupby() and agg().
Generated category-wise sales summaries.
Used describe() for statistical analysis.
Checked missing values using isnull().sum().
Formula
Total Sales = Units Sold × Unit Price

Output File
cleaned_sales.csv

This file contains the cleaned sales dataset with calculated total sales.

Q5.2: Multi-Chart Student Performance Report
Objective
To analyze the academic performance of 25 students across five subjects and visualize the results using three different Matplotlib charts.

Dataset Description
The dataset contains 25 students and five subjects:

Python
Java
Maths
English
Science
Operations Performed
Created a Pandas DataFrame containing 25 students.
Calculated total marks for each student.
Calculated the overall percentage.
Assigned grades using conditional statements.
Calculated subject-wise average marks.
Calculated grade distribution.
Generated three different charts.
Saved the charts as high-resolution PNG images.
Exported the complete student report into a CSV file.
Grade Classification
Percentage	Grade
90–100	A
75–89.99	B
60–74.99	C
40–59.99	D
Below 40	F
Charts Generated
1. Bar Chart – Average Marks per Subject
Displays the average marks obtained in Python, Java, Maths, English, and Science.

Features:

Subject-wise comparison
Value labels
Title and axis labels
Legend and grid
File: subject_average.png

2. Pie Chart – Student Grade Distribution
Displays the percentage distribution of students in different grade categories.

Features:

Grade-wise percentage
Exploded largest slice
Percentage labels
Legend and title
File: grade_distribution.png

3. Histogram – Overall Percentage Distribution
Displays the frequency distribution of students according to their overall percentages.

Features:

Percentage intervals
Frequency distribution
Title and axis labels
Legend and grid
File: percentage_histogram.png

Output Files
student_performance.csv
subject_average.png
grade_distribution.png
percentage_histogram.png
Project Folder Structure
Pandas_Data_Analysis/
│
├── Q5_1_Sales_Analysis.py
├── Q5_2_Student_Performance.py
│
├── cleaned_sales.csv
├── student_performance.csv
│
├── subject_average.png
├── grade_distribution.png
├── percentage_histogram.png
│
└── README.md
How to Run the Project
Step 1: Install Python
Install Python on your computer.

Step 2: Install Required Libraries
pip install pandas numpy matplotlib
Step 3: Open the Project
Open the project folder in VS Code.

Step 4: Run Q5.1
python Q5_1_Sales_Analysis.py
Step 5: Run Q5.2
python Q5_2_Student_Performance.py
Step 6: Check Generated Files
After successful execution, the CSV reports and PNG charts will be saved in the project folder.

Learning Outcomes
After completing this project, the following concepts were learned:

Working with Pandas Series and DataFrames.
Handling missing and duplicate data.
Performing data cleaning and preprocessing.
Using indexing and data alignment.
Performing grouping and aggregation operations.
Calculating statistical summaries.
Creating visualizations using Matplotlib.
Exporting data into CSV and PNG formats.
Analyzing sales and student performance data.
Conclusion
This project demonstrates the practical application of Python libraries such as Pandas, NumPy, and Matplotlib for data analysis and visualization.

The first program focuses on cleaning and analyzing sales transactions, while the second program evaluates student performance and represents the results through different charts.

Overall, this project improves understanding of data preprocessing, statistical operations, data aggregation, and graphical representation of information.

Project Type: Python Data Analysis
Topics: Pandas, NumPy, Data Cleaning, Data Aggregation, Matplotlib
IDE: Visual Studio Code


**GitHub par upload karte waqt:** `README.md` naam se file save karna aur dono Python programs ko diye gaye folder structure ke according rakhna.
