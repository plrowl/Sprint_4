import pytest
from main import BooksCollector


def test_add_new_book_valid_title(collector):
    collector.add_new_book("Хроники Амбера")
    assert "Хроники Амбера" in collector.get_books_genre()


def test_add_new_book_long_title(collector):
    long_name = "А" * 41
    collector.add_new_book(long_name)
    assert long_name not in collector.get_books_genre()


def test_add_new_book_initial_genre_empty(collector):
    collector.add_new_book("Основание")
    assert collector.get_book_genre("Основание") == ""


@pytest.mark.parametrize("genre", ["Фантастика", "Комедии"])
def test_set_book_genre_allowed(collector, genre):
    collector.add_new_book("451° по Фаренгейту")
    collector.set_book_genre("451° по Фаренгейту", genre)
    assert collector.get_book_genre("451° по Фаренгейту") == genre


def test_get_book_genre_existing(collector):
    collector.add_new_book("Метро 2033")
    collector.set_book_genre("Метро 2033", "Фантастика")
    assert collector.get_book_genre("Метро 2033") == "Фантастика"


def test_get_books_with_specific_genre_returns_titles(collector):
    collector.add_new_book("Хроники Амбера")
    collector.set_book_genre("Хроники Амбера", "Фантастика")
    collector.add_new_book("Основание")
    collector.set_book_genre("Основание", "Фантастика")

    assert set(collector.get_books_with_specific_genre("Фантастика")) == {
        "Хроники Амбера", "Основание"
    }

def test_get_books_genre_full_mapping(collector):
    collector.add_new_book("Кладбище домашних животных")
    collector.set_book_genre("Кладбище домашних животных", "Ужасы")
    collector.add_new_book("Золотой телёнок")
    collector.set_book_genre("Золотой телёнок", "Комедии")

    assert collector.get_books_genre() == {
        "Кладбище домашних животных": "Ужасы",
        "Золотой телёнок": "Комедии",
    }


def test_get_books_for_children_excludes_age_restricted(collector):
    collector.add_new_book("Десять негритят")
    collector.set_book_genre("Десять негритят", "Детективы")
    collector.add_new_book("Алиса в стране чудес")
    collector.set_book_genre("Алиса в стране чудес", "Фантастика")

    assert collector.get_books_for_children() == ["Алиса в стране чудес"]


def test_add_book_in_favorites_added(collector):
    collector.add_new_book("Доктор Айболит")
    collector.add_book_in_favorites("Доктор Айболит")
    assert "Доктор Айболит" in collector.get_list_of_favorites_books()


def test_delete_book_from_favorites_updates_list(collector):
    collector.add_new_book("Алиса в стране чудес")
    collector.add_book_in_favorites("Алиса в стране чудес")
    assert collector.get_list_of_favorites_books() == ["Алиса в стране чудес"]
    collector.delete_book_from_favorites("Алиса в стране чудес")
    assert collector.get_list_of_favorites_books() == []
