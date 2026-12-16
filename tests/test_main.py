import pytest

from main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_clean_text_is_unchanged(client):
    resp = client.post("/do", data={"string": "hello world foo", "op": "rp"})
    assert resp.status_code == 200
    assert resp.get_json() == {"res": "hello world foo"}


def test_rp_masks_blocked_word_with_same_length(client):
    resp = client.post("/do", data={"string": "hello zebi there", "op": "rp"})
    assert resp.status_code == 200
    assert resp.get_json() == {"res": "hello **** there"}


def test_rm_removes_blocked_word(client):
    resp = client.post("/do", data={"string": "hello zebi there", "op": "rm"})
    assert resp.status_code == 200
    assert resp.get_json()["res"].split() == ["hello", "there"]


def test_obfuscated_spelling_is_caught(client):
    resp = client.post("/do", data={"string": "ZZEEBB ok", "op": "rp"})
    assert resp.get_json() == {"res": "****** ok"}


def test_missing_string_returns_400(client):
    resp = client.post("/do", data={"op": "rp"})
    assert resp.status_code == 400
    assert "error" in resp.get_json()


def test_invalid_op_returns_400(client):
    resp = client.post("/do", data={"string": "hello", "op": "xx"})
    assert resp.status_code == 400
    assert resp.get_json() == {"error": "invalid param op"}


def test_get_is_rejected(client):
    resp = client.get("/do")
    assert resp.status_code == 405
