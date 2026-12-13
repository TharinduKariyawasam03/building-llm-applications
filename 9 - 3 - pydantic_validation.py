
from pydantic import BaseModel, ValidationError


class Movie(BaseModel):
    title: str
    year: int


# Example 1: String converted into an integer
print(Movie(title="Inception", year="2010"))


# Example 2: Invalid title type
try:
    Movie(title=2010, year=2010)

except ValidationError as error:
    print(error)

