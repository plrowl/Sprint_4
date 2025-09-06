Sprint_4
Для запуска: pytest -v test.py


add_new_book  
- test_add_new_book_valid_title — книга с валидным названием добавляется  
- test_add_new_book_long_title — книга с названием длиннее 40 символов не добавляется  
- test_add_new_book_initial_genre_empty — у новой книги жанр пустой  

set_book_genre  
- test_set_book_genre_allowed — устанавливается разрешённый жанр  

get_book_genre  
- test_get_book_genre_existing — возвращается жанр книги, если он задан  

get_books_with_specific_genre  
- test_get_books_with_specific_genre_returns_titles — возвращаются книги выбранного жанра  

get_books_genre  
- test_get_books_genre_full_mapping — возвращается словарь всех книг с жанрами  

get_books_for_children  
- test_get_books_for_children_excludes_age_restricted — книги с возрастным рейтингом не попадают в список для детей  

add_book_in_favorites  
- test_add_book_in_favorites_added — книга добавляется в избранное  

delete_book_from_favorites / get_list_of_favorites_books  
- test_delete_book_from_favorites_updates_list — книга удаляется из избранного и список обновляется  
