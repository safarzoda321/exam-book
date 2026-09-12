from django.shortcuts import render ,redirect , get_object_or_404
from .models import Author , Book

def home(request):
    render(request , 'main/home.html')


def author_l(request):
    authors = Author.objects.all()

    return render(request , 'main/author_l.html' , {'authors' : authors})

def author_creat(request):
    if request.method == 'POST':
        firs_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        birth = request.POST.get('birth')

        Author.objects.create( firs_name = firs_name , last_name = last_name , birth = birth)
        return redirect('author_l')
    return render(request , 'main/creat_author.html')


def book_l(request):
    books = Book.objects.all()
    return render(request , 'main/book_l.html' , {'books':books})

def detail_book(request , id):
    book = get_object_or_404(Book,id=id)
    return render(request , 'detail_book.html' , {'book':book})

def cread_book(request):
    authors = Author.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        pages = request.POST.get('pages')
        price = request.POST.get('price')
        author_id = request.POST.get('author')
        Book.objects.create(title = title , description = description , pages = pages , price = price)
        return redirect('book_l')
    return render(request , 'main/creat_book,html')

def update_book(request , id):
    book = get_object_or_404(Book,id=id)
    authors = Author.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        pages = request.POST.get('pages')
        price = request.POST.get('price')
        author_id = request.POST.get('author')
        Book.objects.create(title = title , description = description , pages = pages , price = price  )
        book.save()
        return redirect('book_l')
    return render(request , 'main/update_book.html')


def delet_book(request , id):
    book = get_object_or_404(Book , id = id)
    if request.method == 'POST':
        book.delete()
        return redirect('book_l')
    return render(request , 'main/delet_book.html')