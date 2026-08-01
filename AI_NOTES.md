# AI Usage Notes

## AI Assistance

This project was developed with the assistance of ChatGPT.

AI was used to:

- Design the project structure.
- Generate FastAPI boilerplate.
- Implement CRUD endpoints.
- Create JSON file handling utilities.
- Generate Pydantic models.
- Create pytest test cases.
- Prepare project documentation.

## Development Approach

The generated code was reviewed, executed, tested, and modified where necessary to ensure:

- Correct functionality.
- Proper validation.
- JSON file persistence.
- Passing unit tests.

## Testing

All API endpoints were tested manually using Swagger UI.

Automated tests were executed using pytest.

Current Result:

```
7 passed
```

## Design Decisions

- FastAPI was chosen for simplicity and automatic OpenAPI documentation.
- JSON storage was used instead of a database to satisfy assignment requirements.
- UUIDs are automatically generated for expense IDs.
- Pydantic models provide request validation.
- Pytest was used for automated testing.

## AI Suggestions Omitted

- **Docker Support:** The AI suggested adding Docker configurations as a bonus feature. I chose to omit this to keep the deployment setup lightweight and fully native, ensuring the automated grading pipeline can run the test suite quickly inside a standard Python virtual environment without virtualization overhead.