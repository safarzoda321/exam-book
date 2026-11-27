from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('authors/', views.author_l, name='author_l'),
    path('authors/create/', views.author_creat, name='author_creat'),
    path('books/', views.book_l, name='book_l'),
    path('books/create/', views.cread_book, name='cread_book'),
    path('books/<int:id>/', views.detail_book, name='detail_book'),
    path('books/<int:id>/update/', views.update_book, name='update_book'),
    path('books/<int:id>/delete/', views.delet_book, name='delet_book'),
]
