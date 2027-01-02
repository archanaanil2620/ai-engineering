import pandas as pd

#Series creation - Shows the index and values of the series
# series = pd.Series([1, 2, 3, 4, 5])
# print(series)

#We can also give our own index to the series
# series = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])      
# print(series)

#Series has string values as well - 2 is string value here so dtype it is showing as object 
# series = pd.Series([1,'2', 3, '4', 5], index=['a', 'b', 'c', 'd', 'e' ])
# print(series)

#Accessing the values of the series using index
series = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])
# print(series['a'])
#print(series.loc['a'])
#print(series.iloc[2])

#DATAFRAME
#Creating a dataframe using dictionary      
import pandas as pd
Mydict = {'Name': ['Anil', 'John', 'Alice'], 'Age': [25, 30, 28], 'City': ['New York', 'Los Angeles', 'Chicago']}
#df = pd.DataFrame(Mydict)   
df = pd.DataFrame(Mydict, index=['Emp1', 'Emp2', 'Emp3']) 
# Accessing the columns in any particular row using loc and iloc  
#df.loc[['Emp1'],['Name','Age']]
#print(df)

#Based on the rows if we want to access the columns we can use 
#df['Name'].loc['Emp1']

#Creating/Adding new row
df=pd.DataFrame(Mydict, index=['Emp1', 'Emp2', 'Emp3'])
new_row = pd.DataFrame({'Name': ['Bob'], 'Age': [35], 'City': ['San Francisco']}, index=['Emp4'])
df = pd.concat([df, new_row])       
print(df)