# DAY3_DATA_ANALYST_REPORT
Day 3 provided hands-on experience with the core tools of a data analyst: Excel, Python, and SQL. This helped in understanding how raw data is transformed into meaningful insights through structured processes.

Day 3 Report — Data Analyst Track
◈ Setup Status
Python installed and working (verified using python --version)
VS Code installed with Python extension
Required libraries installed: pandas, numpy, matplotlib, seaborn
MySQL Server and MySQL Workbench installed and configured
Git initialized and connected to GitHub

◈ Task Inventory
Created dataset in Excel with columns: Name, Age, Salary, City
Added 20+ rows with diverse data
Applied sorting (Salary: High → Low)
Applied filtering (City-based filtering)

Calculated:
Average Salary using Excel
Total Payroll using Excel
Exported dataset as CSV file
Loaded CSV into Python using pandas

Performed data analysis:
Used df.head() to preview data
Used df.info() to inspect data types
Used df.describe() for statistical summary
Checked missing values using df.isnull().sum()

Created visualizations:
Bar chart for average salary by city
Histogram for salary distribution
Performed SQL operations:
Created database and table
Inserted records
Queried data using SELECT, WHERE, ORDER BY

◈ Debugging Log
1. MySQL Connection Issue
Error: "Local Instance MySQL not visible"
Cause: Only MySQL Workbench was installed, server was missing
Solution: Installed MySQL Server using MySQL Installer (Developer Default)
2. MySQL Password Issue
Error: Installer asked for "Current Root Password"
Cause: Previous incomplete installation
Solution: Uninstalled MySQL completely and reinstalled fresh setup with new password
3. CSV File Not Found in Python
Error: FileNotFoundError
Cause: Incorrect file path
Solution: Moved CSV file to project folder and used correct file name

◈ Key Insights
Understood the complete data lifecycle: data creation → cleaning → analysis → visualization
Learned how groupby() helps in aggregating data for meaningful insights
Realized that most real-world time is spent in data cleaning
Understood how SQL is used to extract filtered data before analysis
