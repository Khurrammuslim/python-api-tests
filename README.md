# Python API Tests

API tests for [restful-booker](https://restful-booker.herokuapp.com) using pytest and requests.

## Coverage
- Health check and authentication
- Booking CRUD and filtering
- Negative and authorization cases
- JSON schema validation

## Run
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Findings
- Bad credentials return 200 instead of 401
- Missing required fields return 500 instead of 400