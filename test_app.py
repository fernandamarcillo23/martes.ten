from app import app


def test_home_status_code():
    """Verifica que la ruta principal responda con código HTTP 200."""
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_home_content():
    """Verifica que la página principal incluya el contenido de NovaTech."""
    client = app.test_client()
    response = client.get("/")
    assert b"NovaTech" in response.data
