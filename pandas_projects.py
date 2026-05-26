#Student Performance Analysis System
'''
This project combines:

DataFrame creation
filtering
sorting
missing values
feature engineering
statistics
groupby()
aggregations'''

import pandas as pd
import numpy as np

students = {
    "Student": [
        "Rahul", "Ananya", "Kiran", "Megha",
        "Arjun", "Sneha", "Rohit", "Divya",
        "Aman", "Priya"
    ],

    "Department": [
        "CSE", "ECE", "CSE", "MECH",
        "ECE", "CSE", "MECH", "ECE",
        "CSE", "MECH"
    ],

    "Math": [
        88, 92, np.nan, 75,
        64, 89, 58, 91,
        84, np.nan
    ],

    "Science": [
        90, 85, 78, np.nan,
        70, 95, 60, 88,
        82, 76
    ],

    "English": [
        85, 90, 72, 80,
        np.nan, 93, 65, 87,
        79, 74
    ],

    "Attendance": [
        95, 98, 80, 85,
        75, 99, 70, np.nan,
        88, 82
    ]
}

df = pd.DataFrame(students)

#Task 1 Data Exploration
print("Task 1\n")
print("DataFrame",df,"\n")
print("df Head",df.head(),"\n")
print("df Shape",df.shape,"\n")
print("df Columns",df.columns,"\n")
print("df info",df.info(),"\n")

#Task 2 Finding missing values per column
print("Task 2\n")
print("df Null",df.isnull(),"\n")
print("df Null Count",df.isnull().sum(),"\n")

#Data Cleaning
#Task 3 fill mising values of the columns

print("Task 3\n")

df["Math"] = df["Math"].fillna(df["Math"].mean())
df["Science"] = df["Science"].fillna(df["Science"].mean())
df["English"] = df["English"].fillna(df["English"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
print(df,"\n")

#Featuring Engineering
#Task 4 find total
print("Task 4\n")
df["Total"] = df["Math"] + df["Science"] + df["English"]
print(df,"\n")

#Task 5 find average 
print("Task 5 \n")
df["Average"] = df["Total"] / 3
print("Average", df["Average"], "\n")

#Task 6
print("Task 6\n")
result = df["Average"] >= 75

print(result,"\n")

#Filtering
#Task 7
print("Task 7\n")
print("df total > 80",df[df["Average"] > 80],"\n")

#Task 8
print("Task 8\n")
print(df[df["Attendance"] < 85],"\n")

#Sorting
#Task 9 sort students by highest total marks
print("Task 9\n")
total_highest_sorted = df.sort_values(by = "Total", ascending=False)
print(total_highest_sorted)

#Task 10
print("Task 10\n")
lowest_attendance = df.sort_values(by = "Attendance", ascending=True)
print(lowest_attendance)

#GroupBy Analysis
#Task 11 find department wise avg toal marks
print("Task 11\n")
dep_wise_avg_total = df.groupby("Department")["Total"].mean()
print(dep_wise_avg_total,"\n")

#task 12
print("Task 12\n")
dep_wise_max_avg = df.groupby("Department")["Total"].mean().max()
print(dep_wise_max_avg,"\n")

#Task 13
print("Task 13\n")
dep_wise_count = df.groupby("Department")["Department"].count()
print(dep_wise_count,"\n")

#Advanced Analytics
#task 14 find top performing student
print("Task 14\n")
sort_with_highest_marks_descending = df.sort_values(by = "Total", ascending = False)
print(sort_with_highest_marks_descending.iloc[0],"\n")

#task 15
print("Task 15\n")
student_with_lowest_att = df.sort_values(by="Attendance", ascending = True)
print(student_with_lowest_att.iloc[0],"\n")

