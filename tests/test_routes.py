import json

import pytest

import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(app_module, 'DATA_FILE', str(tmp_path / 'data.json'))
    app_module.app.config['TESTING'] = True
    return app_module.app.test_client()


def stored():
    with open(app_module.DATA_FILE, encoding='utf-8') as f:
        return json.load(f)['bloggers']


def test_index_creates_seed_data(client):
    assert client.get('/').status_code == 200
    assert len(stored()) == 30


def test_add_and_remove_blogger(client):
    client.get('/')
    client.post('/add_blogger', data={'name': 'New Blog', 'url': 'https://example.com'})
    new = [b for b in stored() if b['name'] == 'New Blog']
    assert len(new) == 1
    client.post(f"/remove_blogger/{new[0]['id']}")
    assert not [b for b in stored() if b['name'] == 'New Blog']


def test_add_blogger_requires_name_and_url(client):
    assert client.post('/add_blogger', data={'name': ''}).status_code == 400


def test_toggle_link_adds_then_removes(client):
    client.get('/')
    client.post('/toggle_link', data={'from_id': 1, 'to_id': 30})
    assert 30 in next(b for b in stored() if b['id'] == 1)['links_to']
    client.post('/toggle_link', data={'from_id': 1, 'to_id': 30})
    assert 30 not in next(b for b in stored() if b['id'] == 1)['links_to']


@pytest.mark.parametrize('form, status', [
    ({}, 400),
    ({'from_id': 'x', 'to_id': 2}, 400),
    ({'from_id': 1, 'to_id': 1}, 400),
    ({'from_id': 1, 'to_id': 999}, 404),
])
def test_toggle_link_rejects_bad_input(client, form, status):
    client.get('/')
    assert client.post('/toggle_link', data=form).status_code == status


@pytest.mark.parametrize('damping', ['abc', '0', '1', '1.5'])
def test_calculate_rejects_bad_damping(client, damping):
    client.get('/')
    assert client.post('/calculate_pagerank', data={'damping_factor': damping}).status_code == 400


def test_calculate_pagerank_sums_to_one(client):
    client.get('/')
    client.post('/calculate_pagerank', data={'damping_factor': '0.85'})
    assert abs(sum(b['pagerank'] for b in stored()) - 1.0) < 1e-6


def test_unknown_blogger_page_is_404(client):
    client.get('/')
    assert client.get('/blogger/999').status_code == 404
