import pytest
from app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Smart Organic Farming Assistant' in response.data


def test_crop_recommendation_works(client):
    response = client.post('/crop-advisor', data={
        'soil_type': 'Black Soil',
        'ph': '6.8',
        'temperature': '28',
        'rainfall': '800',
        'water': 'Moderate',
        'season': 'Kharif',
        'farm_size': '2',
        'category': 'Vegetable',
        'goal': 'High yield'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Tomato' in response.data or b'Crop Recommendations' in response.data
