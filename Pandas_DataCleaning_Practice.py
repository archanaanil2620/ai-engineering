import pandas as pd

# data_set=pd.read_csv('C:/Users/Anil/Documents/ai-engineering/employees_messy.csv')
# print(data_set)

#We can make specific columns as index columns using index_col parameter
# data_set=pd.read_csv('C:/Users/Anil/Documents/ai-engineering/employees_messy.csv', index_col='employee_id')
# print(data_set) 

#Filtering the data based on some conditions
# filtered_data=data_set[data_set['age']>30]
# print(len(filtered_data))

#Multiple conditions can be applied using & and | operators
# filtered_data=data_set[(data_set['age']>30) & (data_set['department']=='HR')]
# print(len(filtered_data)) 


#Slicing the data based on some conditions
#print(data_set.loc[178:194])

#Aggegregation functions can be applied on the data to get some insights
#For example, we can get the average salary of employees in each department using groupby function
df=pd.read_csv('C:/Users/Anil/Documents/ai-engineering/employees_messy.csv', index_col='employee_id')
# df.sum(numeric_only=True)

#To specific column
# print(df['age'].max())

#Grouping the data based on some column and applying aggregation functions on it
#print(df.groupby('department')['experience_years'].mean())

#Removing specific column from the data

cleaned_data=df.drop(columns=["remote"])
# print(cleaned_data.to_string())

#Removing the data with no proper values
# cleaned_data=cleaned_data.dropna(subset=["name","age","department"])
# print(len(cleaned_data))
# print(cleaned_data.to_string())

#Remove duplicates 
# cleaned_data=cleaned_data.drop_duplicates(subset=["name"])
# cleaned_data=cleaned_data.dropna(subset=["name","age","department"])
# print(len(cleaned_data))
# print(cleaned_data.to_string())

#Replacing the values
cleaned_data=cleaned_data.replace({"department":{"Data":"DATA", "Engineering":"ENGINEERING"}})
print(cleaned_data)     