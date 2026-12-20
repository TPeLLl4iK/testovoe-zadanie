import pytest


CLIENT_PHONE = "+70000000001"


@pytest.fixture
def client_id(test_api):
    response = test_api.post("/clients", json={"name": "Анна", "phone": CLIENT_PHONE})
    assert response.status_code == 201, response.text
    return response.json()["data"]["id"]


def buy_membership(test_api, client_id, tariff_id, *, expected_status=201):
    response = test_api.post(f"/clients/{client_id}/memberships", json=tariff_id)
    assert response.status_code == expected_status, response.text


def get_membership(test_api, client_id):
    response = test_api.get(f"/clients/{client_id}")
    assert response.status_code == 200, response.text
    return response.json()["membership"]


def mark_visit(test_api, client_id, *, expected_status=200):
    response = test_api.post(f"/clients/{client_id}/visits")
    assert response.status_code == expected_status, response.text
    return response.json()


def test_duplicate_phone(test_api, client_id):
    response = test_api.post("/clients", json={"name": "Иван", "phone": CLIENT_PHONE})
    assert response.status_code == 409, response.text


def test_visit_decreases_balance(test_api, client_id):
    buy_membership(test_api, client_id, tariff_id=1)
    assert get_membership(test_api, client_id)["remaining_lessons"] == 1

    assert mark_visit(test_api, client_id)["remaining_lessons"] == 0
    mark_visit(test_api, client_id, expected_status=400)
    assert get_membership(test_api, client_id)["remaining_lessons"] == 0


def test_unlimited_visits(test_api, client_id):
    buy_membership(test_api, client_id, tariff_id=3)
    assert get_membership(test_api, client_id)["remaining_lessons"] is None

    for _ in range(3):
        assert mark_visit(test_api, client_id)["remaining_lessons"] is None

    membership = get_membership(test_api, client_id)
    assert membership["remaining_lessons"] is None
    assert membership["is_membership_active"] is True


def test_second_active_membership(test_api, client_id):
    buy_membership(test_api, client_id, tariff_id=2)
    first = get_membership(test_api, client_id)
    assert first["is_membership_active"] is True

    buy_membership(test_api, client_id, tariff_id=3, expected_status=409)
    assert get_membership(test_api, client_id) == first

