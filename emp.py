import pandas as pd
# create employee dataset
dataa = {
    "EmpID" : [101,102,103,104,105],
    "EmpName" : ["Shruti" , "Amina" , "Sanvi" , "Pooja" , "Asad"],
    "salary" : [2500,3500,4000,3000,45000]
}
# convert into dataframe
df = pd.DataFrame(dataa)
# display dataset
print(df)
#save dataset into csv file
df.to_csv(path_or_buf="emp.csv" , index=False)
print("Dataset created successfully")

#add new record with missing values
#read existing employee dataset
df = pd.read_csv("emp.csv")
#add a new employee record with missing salary
new_record = {
    "EmpID" : 106 ,
    "EmpName" : "kirti" ,
    "salary" : None  #none represent a missing value in pyhton
}
# add new record to dataframe
df.loc[len(df)]= new_record
#sava updated dataset
df.to_csv(path_or_buf="emp.csv", index=False)
# display updated dataset
print(df)
print("New dataset created successfully")
df = pd.read_csv("emp.csv")

#fill the missing values using fillna()
#read existing employee dataset
df = pd.read_csv("emp.csv")
#fill missing salary with 30000
df["salary"] = df["salary"].fillna(30000)
#save update dataset
df.to_csv(path_or_buf="emp.csv", index=False
#dispaly update dataset
print("\n after filling missing dat :")
print(df)
print("\n missing value filled successfully :")
df = pd.read_csv("emp.csv")