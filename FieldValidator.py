from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int = Field(gt=0, lt=120)
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domain = ['hdfc.com','icici.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domain:
            raise ValueError('Not a valid domain')

        return value

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls,value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('AGE should be valid')

        
def insert_patient_dasta(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.contact_details)
    print(patient.married)
    print(patient.allergies)
    print(patient.email)
    print('inserted')

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.email)
    print(patient.contact_details)
    print(patient.married)
    print(patient.allergies)
    print('Updated')

Patient_info = {'name': 'niga', 'age': '30', 'email': 'niga@icici.com', 'weight': '60.0', 'married': '0', 'allergies': ['Pollen','AIDS'],
                'contact_details': {'email':'abc', 'phone':'67890000000'} }

patient1= Patient(**Patient_info)

update_patient_data(patient1)