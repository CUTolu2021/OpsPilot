def validate_repository_page(page_data):
    if isinstance(page_data, list):
        for data in page_data:
            if isinstance(data, dict):
                if "name" in data:
                    continue
                else:
                    raise ValueError("Key name does not exist")
            else:
                raise ValueError("Expected a dictionary")
    else:
        raise ValueError("Expected a list of repositories") 
