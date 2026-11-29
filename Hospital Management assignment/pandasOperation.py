import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

patients = ['Aman', 'Riya', 'Karan', 'Neha', 'Rahul',
            'Priya', 'Ankit', 'Sneha', 'Rohit', 'Pooja']

age = [25, 32, 45, 60, 28, 55, 40, 35, 65, 22]

treatment_cost = [5000, 8000, 12000, 20000, 6000,
                  15000, 10000, 7000, 25000, 4000]

days_admitted = [2, 4, 7, 10, 3, 8, 5, 3, 12, 2]

recovery = [90, 85, 75, 60, 95, 70, 80, 88, 55, 98]

df = pd.DataFrame({
    "Patients": patients,
    "Age": age,
    "Treatment_Cost": treatment_cost,
    "Days_Admitted": days_admitted,
    "Recovery": recovery
})

# 2 # Display first five records
# print("First five records:")
# print(df.head())

# # Display last five records
# print("\nLast five records:")
# print(df.tail())



#solution 3 == Display the shape, column names, and data types of the DataFrame.
# print(df.shape)


#solution 4==  Add a new column named "Age_Group" using the following conditions:
#  - Age below 30: Young
#    - Age between 30 and 50 (inclusive): Adult
#    - Age above 50: Senior 
# df["Age_Group"]=np.where(
#   df["Age"]<30,
#   "Young",
#   np.where(
#     df["Age"]<50,
#     "Adult",
#     "Senior"
#   )
# )
# print(df["Age_Group"])
# print(df)


#solution 5 =  5. Add a new column named "Status" using the following conditions:
   
  #  - Recovery greater than or equal to 80%: Good
  #  - Recovery below 80%: Needs Attention

# df["Status"]= np.where(df["Recovery"] >80,"Good","Need Attention")
# print(df)



#6 Display all patients whose treatment cost is greater than ₹10,000.
# all=np.array(df[df["Treatment_Cost"] > 10000])
# print(all)

name = np.array(df["Patients"])
conditions = np.where(df["Treatment_Cost"] > 10000)
print(name[conditions])