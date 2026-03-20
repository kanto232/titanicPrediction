from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib
model = joblib.load('log_model.pkl')
scaler = joblib.load('scaler.pkl')
titanic_app = FastAPI()
sex_list = ['male', 'female']
class TitanicSchema(BaseModel):
    Pclass: int
    Sex: str
    Age: float
    Fare: float
    Embarked_Q: int
    Embarked_S: int

@titanic_app.post('/predict', response_model=dict)
async def predict_titanic(titanic: TitanicSchema):
    titanic_dict = titanic.model_dump()
    sex_value = 1 if titanic_dict['Sex'] == 'male' else 0
    titanic_data = [titanic_dict['Pclass'], sex_value, titanic_dict['Age'], titanic_dict['Fare'], titanic_dict['Embarked_Q'], titanic_dict['Embarked_S']]
    scaler_data = scaler.transform([titanic_data])
    pred = model.predict(scaler_data)[0]
    final_pred = 'Survived' if pred == 1 else 'Not Survived'

    return {'Answer': final_pred}

if __name__ == '__main__':
    uvicorn.run(titanic_app, host='127.0.0.1', port=8000)
