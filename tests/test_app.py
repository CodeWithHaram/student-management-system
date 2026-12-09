import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / 'test.db'))
    app.config['TESTING'] = True
    return app.test_client()


def add_student(client):
    return client.post(
        '/add',
        data={'name': 'Hoor Ul Ain', 'email': 'hoor@example.com', 'department': 'SE'},
        follow_redirects=True,
    )


def test_home_page_loads(client):
    response = client.get('/')
    assert response.status_code == 200


def test_add_and_view_student(client):
    response = add_student(client)
    assert b'Hoor Ul Ain' in response.data


def test_update_student(client):
    add_student(client)
    response = client.post(
        '/edit/1',
        data={'name': 'Haram', 'email': 'haram@example.com', 'department': 'CS'},
        follow_redirects=True,
    )
    assert b'Haram' in response.data
    assert b'Hoor Ul Ain' not in response.data


def test_delete_student(client):
    add_student(client)
    client.post('/delete/1')
    response = client.get('/')
    assert b'Hoor Ul Ain' not in response.data


def test_search_student(client):
    add_student(client)
    response = client.get('/?q=Hoor')
    assert b'Hoor Ul Ain' in response.data
    response = client.get('/?q=Nobody')
    assert b'Hoor Ul Ain' not in response.data
