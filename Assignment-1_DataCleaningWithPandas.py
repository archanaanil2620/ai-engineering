import pandas as pd

data_set = pd.read_csv('C:\\Users\\Anil\\Documents\\ai-engineering\\employees_messy.csv')
#print(data_set)



#STEP1 :Removing duplicates
cleaned_data = data_set.drop_duplicates()
#data_set.drop_duplicates(inplace=True)
#print(cleaned_data)

#STEP2": Fixing the extra spaces and Mixed capitals

#Removes spaces only at the beginning and end of the department column values
cleaned_data["department"] = cleaned_data["department"].str.strip()
#print(cleaned_data.to_string()) 

cleaned_data = cleaned_data.replace({
"department": {"Data": "DATA", 
"Engineering": "ENGINEERING", 
"engineering": "ENGINEERING", 
"sales": "Sales"
}})
# print(cleaned_data.to_string())
# print(len(cleaned_data))

#STEP3:Removing the $ and commas from the salary column values
cleaned_data["salary_usd"] = cleaned_data["salary_usd"].str.replace("$", "", regex=False)
cleaned_data["salary_usd"] = cleaned_data["salary_usd"].str.replace(",", "", regex=False)   
#print(cleaned_data.to_string())
#print(len(cleaned_data))

#STEP4:Replacing the missing values in the salary column with 1000
#print(cleaned_data["salary_usd"].isnull().sum())

#Convert string values into numeric as currently in string format
cleaned_data["salary_usd"] = pd.to_numeric(
    cleaned_data["salary_usd"], errors="coerce"
)
#Replacing the missing values in the salary column with 0
cleaned_data["salary_usd"] = cleaned_data["salary_usd"].fillna(1000)
#print(cleaned_data.to_string())

#STEP5: Display all dates in join date values in the same format
#STEP6: Replacing the missing values in the join date column with the fixed value 2000-01-01
#print(cleaned_data["join_date"].isnull().sum())
cleaned_data["join_date"] = pd.to_datetime(cleaned_data["join_date"], errors="coerce")
cleaned_data["join_date"] = cleaned_data["join_date"].fillna(pd.Timestamp("2000-01-01"))
cleaned_data["join_date"] = cleaned_data["join_date"].dt.strftime("%Y-%m-%d")
#print(cleaned_data.to_string())

#STEP7: Clean and standardize the values in the remote column by replacing Y with Yes and N with No.
cleaned_data["remote"] = cleaned_data["remote"].replace({"Y": "Yes", "N": "No"})
#print(cleaned_data.to_string())

#STEP8: Replacing the missing vlaues in the rating column by 1
cleaned_data["rating"] = cleaned_data["rating"].fillna(1)
#STEP9: Replacing the missing vlaues in the city column by unknown
cleaned_data["city"] = cleaned_data["city"].fillna("Unknown")
#STEP9: Replacing the missing vlaues in the age column by 25
cleaned_data["age"] = cleaned_data["age"].fillna(25)
#print(cleaned_data.to_string())

#STEP10: Handling the imopossible age values like 230 age and negative age values by replacing them with 25
cleaned_data.loc[(cleaned_data["age"] < 0) | (cleaned_data["age"] > 120), "age"] = 25
print(cleaned_data.to_string())

