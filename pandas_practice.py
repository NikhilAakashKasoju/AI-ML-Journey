import pandas as pd
'''
data = { # dictionary
    "Name": ["Noko", "Rahul", "Anay"],
    "Math": [85, 90, 78],
    "Science": [88, 76, 95]
} 

df = pd.DataFrame(data) # to create a dataframe

print(df,"\n")

print(df["Math"], "\n") # prints all the Math scores
print(df.iloc[1], "\n") # prints all the items from row 1 where name is rahul, math = 90 and science = 76

print(df["Name"],"\n")
print(df.iloc[0],"\n")

#filters
print(df[df["Math"] > 80],"\n") # prints all the ppl who are having score in math > 80
print(df[df["Science"] < 90],"\n") # prints all the ppl who are having score in science < 90

#multiple conditions
print("\n",df[(df["Math"]>80) & (df["Science"]>80)],"\n")
print("\n", df[(df["Math"]>90) | (df["Science"]>90)],"\n")


df["Total"] = df["Math"] + df["Science"] # creating a new column where we add the values from math and science of a row

df["Average"] = (df["Math"] + df["Science"]) / 2 # creatign a new column where we avg of math and sccience of the row

print(df["Total"],"\n")
print(df["Average"],"\n")

print(df) # prints the entire dataframe



#pandas mainly has 3 important structures
#1 Series
#2 DataFrame

numbers = pd.Series([10,20,30,40])
print(numbers,"\n")

import pandas as pd

data = {
    "Name": ["Noko", "Rahul", "Anay"],
    "Age": [22, 24, 21],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print(df)

print(data,"\n")

df = pd.DataFrame(data)
print(df,"\n")
print(df.head(),"\n")
print(df.tail(),"\n")
print(df.shape,"\n")
print(df.columns,"\n")
print(df.info(),"\n")

#Columns
print(df["Name"],"\n")
print(df["Age"],"\n")
print(df["Marks"],"\n")

#Multiple Columns
print(df[["Name", "Age"]],"\n") # why are we using [[]] to refer to the columns instead of one bracket

#using index
print(df.iloc[0],"\n")
#multiple rows
print(df.iloc[0:2],"\n")

#filtering data
high_marks = df[df["Marks"] > 80]
print(high_marks,"\n")

#adding new columns
df["Passed"] = df["Marks"] > 80
print(df,"\n")

#basic statistics
print("Mean: ", df["Marks"].mean(),"\n")
print("Max: ", df["Marks"].max(),"\n")
print("Min: ", df["Marks"].min(),"\n")
print("Describe: ", df["Marks"].describe(),"\n")
print("Info: ", df.info(),"\n")

#Missing Values
import numpy as np

data1 = {
    "Name": ["Noko", "Rahul", "Anay"],
    "Math": [85, np.nan, 78]
}

df1 = pd.DataFrame(data1)
print(df1,"\n")

#checking for missing values
print(df1.isnull(),"\n") #a table of boolean values
print(df1.isnull().sum()) # The columns and the count of missig values

#filling missing values

df1["Math"] = df1["Math"].fillna(df1["Math"].mean()) # filling with fillna(0) or mean of the marks
print(df1,"\n")

#group by 
data2 = {
    "Department": ["HR", "IT", "HR", "IT"],
    "Salary": [30000, 50000, 35000, 60000]
}

df2 = pd.DataFrame(data2)

print(df2.groupby("Department")["Salary"].mean())


#Task 1 Create DataFrame

data = {
    "Name": ["A", "B", "C"],
    "Age": [20, 25, 22],
    "City": ["Bangalore", "Delhi", "Mumbai"]
}

df = pd.DataFrame(data)

print(df,"\n")
print(df["Age"],"\n")
print(df[0:2],"\n")

#Task 2 : Add a new column Adult = Age >= 21

df["Adult"] = df["Age"] >= 21

print(df,"\n")

#Task 3
print(df[df["Age"] > 21],"\n")

#Task 4
print(f"{df["Age"].mean():.2f}")

print(df["Age"].max())


import pandas as pd
import numpy as np

data1 = {
    "Name": ["Rahul", "Ananya", "Kiran", "Megha", "Arjun"],
    
    "Math": [88, 92, np.nan, 75, 64],
    
    "Science": [90, 85, 78, np.nan, 70],
    
    "Attendance": [95, 98, 80, 85, np.nan]
}

df1 = pd.DataFrame(data1)

print(df1,"\n")

print(df1.isnull(),"\n")
print(df1.isnull().sum(),"\n")

df1["Math"] = df1["Math"].fillna(df1["Math"].mean())
df1["Science"] = df1["Science"].fillna(df1["Science"].mean())
df1["Attendance"] = df1["Attendance"].fillna(df1["Attendance"].mean())

highest_math_marks = df1["Math"].max()
print(highest_math_marks,"\n")

#filter strong students total > 160
df1["Total"] = df1["Math"] + df1["Science"]
print(df1[df1["Total"] > 160],"\n")

print(df1["Attendance"].mean(),"\n")
print(df1["Math"].min(),"\n")
print(df1["Science"].max(),"\n")

print(df1,"\n")

#sorting
print("Sorting","\n")
print(df1.sort_values(by="Math", ascending=False),"\n")
print(df1.sort_values(by="Attendance", ascending=False),"\n")
print(df1.sort_values(by="Total", ascending=True),"\n")
print(df1.sort_values(by=["Math", "Science"]),"\n")
'''

import pandas as pd

data = {
    "Employee": [
        "Rahul", "Ananya", "Kiran", "Megha",
        "Arjun", "Sneha", "Rohit", "Divya"
    ],

    "Department": [
        "IT", "HR", "IT", "Finance",
        "HR", "IT", "Finance", "HR"
    ],

    "Salary": [
        60000, 45000, 70000, 50000,
        48000, 65000, 52000, 47000
    ],

    "Experience": [
        2, 1, 4, 3,
        2, 5, 3, 1
    ]
}

df = pd.DataFrame(data)

print(df,"\n")
print(df.groupby("Department")["Salary"].mean(),"\n")
print(df.groupby("Department")["Salary"].max(),"\n")
print(df.groupby("Department")["Employee"].count(),"\n")
print(df.groupby("Department")["Experience"].mean(),"\n")
print(df.groupby("Department").agg(
    Average_Salary = ("Salary", "mean"),
    Maximum_Salary = ("Salary", "max"),
    Minimum_Salary = ("Salary", "min")
),"\n")

print(df.groupby("Department").agg({
    "Salary": ["mean", "max"],
    "Experience": ["mean", "max"]
}),"\n")