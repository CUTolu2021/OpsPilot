import pytest
from validation import validate_repository_page

def test_validation_repo_valid_data():
    validate_repository_page([{"name": "OpsPilot"}])

def test_validation_repo_empty_list():
    validate_repository_page([])

def test_validation_repo_wrong_response():
    with pytest.raises(ValueError):
        validate_repository_page({"message": "Unexpected response"})

def test_validation_repo_missing_name_key():
    with pytest.raises(ValueError):
        validate_repository_page([{"id": 301}])

def test_validation_repo_invalid_list_item():
    with pytest.raises(ValueError):
        validate_repository_page([{"name": "OpsPilot"}, "invalid"])