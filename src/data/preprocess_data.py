import pandas as pd

def preprocess_data (df: pd.DataFrame, target_col: str = "Churn") -> pd.DataFrame :
  
  #Removes the unncessary white spaces in the columns names
  df.columns = df.columns.str.strip()
  
  #Loop dropping multiple possible “ID” columns so handles variations in different datasets safely
  for col in ['customerID', 'CustomerID','customer_id']:
    if col in df.columns:
      df.drop(columns=[col])

    #Change the Yes/No to columns to 1/0
    if target_col in df.columns and df[target_col].dtype == 'object':
      df[target_col] = df[target_col].str.strip().map({'Yes':1, 'No':0})
    
    #Change the total charges column to numeric type 
    if "TotalCharges" in df.columns:
       df['TotalCharges'] = pd.to_numeric(df['TotalCharges'],errors='coerce')
    # SeniorCitizen should be 0/1 ints if present
    if "SeniorCitizen" in df.columns:
        df["SeniorCitizen"] = df["SeniorCitizen"].fillna(0).astype(int)


    #select all columns in the DataFrame with a numeric type and then replaces any NaN values in those numeric columns with 0.
    num_cols = df.select_dtypes(include=["number"]).columns
    df[num_cols] = df[num_cols].fillna(0)


    return df 


