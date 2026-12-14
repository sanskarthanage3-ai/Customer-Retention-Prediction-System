import pandas as pd

data = {
    'Age': [22],
    'Annual_Income': [62708.0],
    'Tenure_Years': [1],
    'Monthly_Spend': [5539.55],
    'Support_Calls_Last_6M': [5],
    'Login_Days_Last_Month': [2],
    'Contract_Type': ['Monthly'],
    'Payment_Method': ['Credit Card'],
    'City': ['Nanded'],
    'Plan_Type': ['Standard'],
    'Primary_Device': ['Android'],
    'Auto_Pay': ['No'],
    'Customer_Satisfaction': [5.0]
}

df = pd.DataFrame(data)

df