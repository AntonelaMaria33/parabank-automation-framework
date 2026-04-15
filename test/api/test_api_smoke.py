import requests
from config.settings import API_BASE_URL


def test_api_is_up():
    response = requests.get(f"{API_BASE_URL}/customers/12212")

    assert response.status_code == 200

def test_get_customer_contains_expected_data():
    response = requests.get(f"{API_BASE_URL}/customers/12212")

    assert response.status_code == 200
    assert "<customer>" in response.text
    assert "<id>12212</id>" in response.text 

def test_get_non_existing_customer():
    response = requests.get(f"{API_BASE_URL}/customers/99999999")

    # ParaBank es inconsistente, así que no asumimos solo 404
    assert response.status_code in [200, 400, 404, 500]

    # validamos que NO devuelve un customer válido
    assert "<customer>" not in response.text       