import os
from pydantic import BaseModel, Field
from google.adk.agents import Agent

class Product(BaseModel):
    name: str
    price: int = Field(ge=0)

root_agent = Agent(name='extractor', model=os.getenv('ADK_MODEL','gemini-2.5-flash'),
                   instruction='Extract product and integer price.', output_schema=Product)
if __name__ == '__main__':
    print(Product.model_validate_json('{"name":"tea","price":20}').model_dump())
