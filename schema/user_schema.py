from pydantic import BaseModel, Field, computed_field, field_validator
from fastapi import HTTPException
from typing import Literal, Annotated
from config.city_tier import tier_1_cities, tier_2_cities
import re

XSS_REGEX = re.compile(r'(?i)<\s*(script|iframe|img|svg|object|embed)|on\w+\s*=|javascript:|data:text/html')

# Pydantic model to validate data
class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=120)]
    weight: Annotated[float, Field(..., gt=0)]
    height: Annotated[float, Field(..., gt=0, lt=2.5)]
    income_lpa: Annotated[float, Field(..., gt=0)]
    smoker: Annotated[bool, Field(...)]
    city: Annotated[str, Field(...)]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(...)]

    @field_validator('city')
    @classmethod
    def city_normalize(cls, city: str):
        if XSS_REGEX.search(city):
            raise HTTPException(status_code=400, detail="Invalid city provided.") 
        return city.strip().title()

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)
    
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"
    
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3