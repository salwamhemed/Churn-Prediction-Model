from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(
    title = "Churn Predicition App ",
    description=" This app will predict the customers that will leave eventally",
    version='1.0.0'
)

@app.get('/')
def root():
    return {"status":"okay"}

class CustomerData(BaseModel):
    gender : 'str'                 # "Male" or "Female"
    SeniorCitizen : 'str'          # "Yes" or "No" 
    Partner : 'str'                # "Yes" or "No" - has partner
    Dependents : 'str'             # "Yes" or "No" - has dependants
    tenure : int                   # Number of months with company
    PhoneService : str             # "Yes" or "No" 
    MultipleLines : str            # "Yes", "No", or "No phone service"
    InternetService : str          # "DSL", "Fiber optic", or "No"
    OnlineSecurity : str           # "Yes", "No", or "No internet service"
    OnlineBackup : str             # "Yes", "No", or "No internet service"
    DeviceProtection : str         # "Yes", "No", or "No internet service" 
    TechSupport : str              # "Yes", "No", or "No internet service"
    StreamingTV : str              # "Yes", "No", or "No internet service"
    StreamingMovies : str          # "Yes", "No", or "No internet service"
    Contract : str                 # "Month-to-month", "One year", "Two year"
    PaperlessBilling : str         # "Yes" or "No"
    PaymentMethod : str            # "Electronic check", "Mailed check", etc.
    MonthlyCharges : float         # Monthly charges in dollars
    TotalCharges : float           # Total charges to date

