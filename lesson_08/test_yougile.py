import pytest
from yougile_api import YougileApi

TOKEN = ""


@pytest.fixture
def api_client():
    return YougileApi(TOKEN)


@pytest.fixture
def temp_project(api_client):
    response = api_client.create_project("Тестовый проект для автотестов")
    assert response.status_code == 201
    project_id = response.json()["id"]
    yield project_id


def test_create_project_positive(api_client):
    response = api_client.create_project("Новый крутой проект")
    assert response.status_code == 201
    assert "id" in response.json()


def test_create_project_negative(api_client):
    response = api_client.create_project("")
    assert response.status_code == 400
    assert "error" in response.json()


def test_update_project_positive(api_client, temp_project):
    project_id = temp_project
    response = api_client.update_project(project_id, "Обновленное название")
    assert response.status_code == 200

    get_response = api_client.get_project(project_id)
    assert get_response.json()["title"] == "Обновленное название"


def test_update_project_negative(api_client):
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = api_client.update_project(fake_id, "Новое имя")
    assert response.status_code == 404


def test_get_project_positive(api_client, temp_project):
    project_id = temp_project
    response = api_client.get_project(project_id)
    assert response.status_code == 200
    assert response.json()["id"] == project_id


def test_get_project_negative(api_client):
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = api_client.get_project(fake_id)
    assert response.status_code == 404
