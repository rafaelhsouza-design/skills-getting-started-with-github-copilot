import pytest
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)


def test_get_activities():
    # Arrange
    # (nenhuma preparação especial necessária)

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "Chess Club" in data
    assert "Programming Class" in data
    assert "Gym Class" in data


def test_signup_success():
    # Arrange
    email = "test1@mergington.edu"
    url = f"/activities/Chess Club/signup?email={email}"

    # Act
    response = client.post(url)

    # Assert
    assert response.status_code == 200
    assert f"Signed up {email} for Chess Club" in response.json()["message"]


def test_signup_duplicate():
    # Arrange
    email = "test2@mergington.edu"
    url = f"/activities/Programming Class/signup?email={email}"
    client.post(url)  # First signup

    # Act
    response = client.post(url)  # Duplicate signup

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up"


def test_signup_activity_not_found():
    # Arrange
    url = "/activities/Nonexistent/signup?email=someone@mergington.edu"

    # Act
    response = client.post(url)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_success():
    # Arrange
    email = "test3@mergington.edu"
    signup_url = f"/activities/Gym Class/signup?email={email}"
    unregister_url = f"/activities/Gym Class/unregister?email={email}"
    client.post(signup_url)  # Signup first

    # Act
    response = client.delete(unregister_url)

    # Assert
    assert response.status_code == 200
    assert f"Removed {email} from Gym Class" in response.json()["message"]


def test_unregister_not_found():
    # Arrange
    url = "/activities/Chess Club/unregister?email=notfound@mergington.edu"

    # Act
    response = client.delete(url)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found"


def test_unregister_activity_not_found():
    # Arrange
    url = "/activities/Nonexistent/unregister?email=someone@mergington.edu"

    # Act
    response = client.delete(url)

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
