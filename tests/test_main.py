
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to the Books API"
    }


def test_get_books():
    response = client.get("/books")

    assert response.status_code == 200

    books = response.json()

    assert len(books) == 3


def test_first_book():
    response = client.get("/books")

    books = response.json()

    assert books[0]["title"] == "Atomic Habits"
    assert books[0]["author"] == "James Clear"


def test_books_have_required_fields():
    response = client.get("/books")
    books = response.json()

    for book in books:
        assert "id" in book
        assert "title" in book
        assert "author" in book


def test_book_ids_are_unique():
    response = client.get("/books")
    books = response.json()

    book_ids = [book["id"] for book in books]

    assert len(book_ids) == len(set(book_ids))
