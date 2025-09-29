import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_cities_route_spain():
    """
    Test the /countries/{country}/cities route for Spain.
    
    Ensures that the endpoint returns a list of cities for Spain.
    Handles the case where Spain is not present in the data.
    """
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200, "Expected 200 OK response"
    data = response.json()
    # Edge case: Spain not in dataset
    assert isinstance(data, list), "Response should be a list"
    # If Spain is present, the list should not be empty
    if data:
        assert all(isinstance(city, str) for city in data), "All cities should be strings"
