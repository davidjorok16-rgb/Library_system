from django.urls import path
from . import views


urlpatterns = [
    # path('admin/', admin.site.urls),
    # path('librarian/book_list/add_book', views.add_book, name= "add_book"),
#     path('', views.add_book, name= "add_book"),
#     path('librarian/book_list/<int:pk>/remove', views.remove_book, name= "remove_book")
    path("", views.home, name="home"),

    path("books/", views.book_list, name="book_list"),

    path("books/add/", views.add_book, name="add_book"),

    path(
        "books/<int:pk>/remove/",
        views.remove_book,
        name="remove_book"
    ),
]