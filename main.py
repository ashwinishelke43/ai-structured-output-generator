
import json
from pydantic import BaseModel, Field, ValidationError, ConfigDict

# STEP 1: Define the strict data schema
class PersonProfile(BaseModel):

    model_config = ConfigDict(strict=True, extra="forbid")

    name: str = Field(min_length=1)
    age: int | None = Field(default=None, ge=1, le=100)
    occupation: str = Field(min_length=1)
    skills: list[str]


# STEP 2: Simulate AI responses (offline mode)
def mock_model_response(attempt):

    if attempt == 1:

        # Intentionally incorrect response
        return json.dumps({
            "name": "Ashwini",
            "age": "twenty",
            "occupation": "Computer Science Student",
            "skills": ["Python", "Java", "Machine Learning"]
        })

    # Correct response after retry
    return json.dumps({
        "name": "Ashwini",
        "age": 20,
        "occupation": "Computer Science Student",
        "skills": ["Python", "Java", "Machine Learning"]
    })


# STEP 3: Generate and validate structured output
def generate_profile():

    max_attempts = 3

    for attempt in range(1, max_attempts + 1):

        print(f"\nAttempt {attempt}/{max_attempts}")

        try:
            raw_output = mock_model_response(attempt)

            print("Received JSON:", raw_output)

            # Reject invalid JSON or incorrect data types
            profile = PersonProfile.model_validate_json(raw_output)

            print("\nSUCCESS! Valid structured output:")
            print(profile.model_dump_json(indent=4))

            return profile

        except ValidationError as error:

            print("\nValidation failed!")
            print(error)

            if attempt < max_attempts:
                print("\nRetrying with a corrected response...")

    raise RuntimeError(
        "Failed to generate valid output after 3 attempts."
    )


# STEP 4: Run the application
if __name__ == "__main__":

    print("=" * 45)
    print(" AI STRUCTURED OUTPUT GENERATOR")
    print(" OFFLINE DEMONSTRATION MODE")
    print("=" * 45)

    try:
        generate_profile()

    except RuntimeError as error:
        print("\nERROR:", error)

