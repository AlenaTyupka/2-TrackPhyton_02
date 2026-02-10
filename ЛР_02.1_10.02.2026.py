BOOKS_DATABASE = [
    {
        "id": 1,
        "name": "test_name_1",
        "pages": 200,
    },
    {
        "id": 2,
        "name": "test_name_2",
        "pages": 400,
    }
]


# TODO написать класс Book


class Book:
    """
    Класс, представляющий книгу.

    Attributes:
        id (int): Идентификатор книги
        name (str): Название книги
        pages (int): Количество страниц в книге
    """

    def __init__(self, id_: int, name: str, pages: int) -> None:
        """
        Инициализирует экземпляр книги.

        Args:
            id_: Идентификатор книги
            name: Название книги
            pages: Количество страниц в книге

        Raises:
            ValueError: Если id_ <= 0, name - пустая строка или pages <= 0
        """
        if id_ <= 0:
            raise ValueError("Идентификатор книги должен быть положительным числом")
        if not name or not name.strip():
            raise ValueError("Название книги не может быть пустым")
        if pages <= 0:
            raise ValueError("Количество страниц должно быть положительным числом")

        self.id = id_
        self.name = name
        self.pages = pages

    def __str__(self) -> str:
        """
        Возвращает строковое представление книги.

        Returns:
            str: Строка в формате 'Книга "название_книги"'
        """
        return f'Книга "{self.name}"'

    def __repr__(self) -> str:
        """
        Возвращает строковое представление для отладки.

        Returns:
            str: Строка в формате Book(id_=1, name='test_name_1', pages=200)
        """
        return f"Book(id_={self.id}, name={repr(self.name)}, pages={self.pages})"


BOOKS_DATABASE = [
    {
        "id": 1,
        "name": "test_name_1",
        "pages": 200,
    },
    {
        "id": 2,
        "name": "test_name_2",
        "pages": 400,
    }
]

if __name__ == '__main__':
    # инициализируем список книг
    list_books = [
        Book(id_=book_dict["id"], name=book_dict["name"], pages=book_dict["pages"])
        for book_dict in BOOKS_DATABASE
    ]

    for book in list_books:
        print(book)  # проверяем метод __str__

    print(list_books)  # проверяем метод __repr__
