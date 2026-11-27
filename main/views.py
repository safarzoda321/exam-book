from django.shortcuts import get_object_or_404, redirect, render

from .forms import AuthorForm, BookForm
from .models import Author, Book


def home(request):
    return render(request, 'home.html')


def author_l(request):
    authors = Author.objects.all()
    return render(request, 'read_author.html', {'authors': authors})


def author_creat(request):
    form = AuthorForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('author_l')
    return render(request, 'cread_author.html', {'form': form})


def book_l(request):
    books = Book.objects.select_related('author').all()
    return render(request, 'read_book.html', {'books': books})


def detail_book(request, id):
    book = get_object_or_404(Book, id=id)
    return render(request, 'detail_book.html', {'book': book})


def cread_book(request):
    form = BookForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_l')
    return render(request, 'cread_book.html', {'form': form})


def update_book(request, id):
    book = get_object_or_404(Book, id=id)
    form = BookForm(request.POST if request.method == 'POST' else None, instance=book)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('book_l')
    return render(request, 'update_book.html', {'form': form, 'book': book})


def delet_book(request, id):
    book = get_object_or_404(Book, id=id)
    if request.method == 'POST':
        book.delete()
        return redirect('book_l')
    return render(request, 'delet_book.html', {'book': book})
