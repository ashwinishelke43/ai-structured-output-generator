# AI Structured Output Generator

A Python-based project that generates structured JSON data and validates it using Pydantic. It includes validation and a retry/repair mechanism to help ensure reliable, typed output.

## Features

- Structured JSON output
- Pydantic schema validation
- Type checking and field validation
- Invalid output rejection
- Retry and repair mechanism
- Automated unit tests

## Tech Stack

- Python 3
- Pydantic
- OpenAI Python SDK
- python-dotenv
- JSON

## Project Structure

```text
ai-structured-output-generator/
│
├── main.py
├── test_main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## Installation

Clone the repository:

```bash
git clone https://github.com/ashwinishelke43/ai-structured-output-generator.git
cd ai-structured-output-generator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Example Output

```json
{
  "name": "Ashwini",
  "age": 20,
  "occupation": "Computer Science Student",
  "skills": ["Python", "Machine Learning"]
}
```

## Validation

The project uses Pydantic to validate generated JSON against a defined schema.

Invalid data, such as an incorrect age type or missing required fields, is rejected.

## Retry and Repair

When generated output fails validation, the retry mechanism attempts to obtain corrected structured output.

## Testing

Run the automated tests:

```bash
python -m unittest -v test_main.py
```

**Test Status:** 6/6 tests passed.

## Internship Task

**Task 02 – Structured Output**

UpStartInterns Artificial Intelligence & Generative AI Internship

## Author

Ashwini Shelke

GitHub: https://github.com/ashwinishelke43

LinkedIn: https://www.linkedin.com/in/ashwini-shelke-ab0215311/

---

*Building reliable AI applications with structured and validated outputs.*