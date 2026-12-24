from django.db.models import Q
from django.shortcuts import get_object_or_404, render
from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

from .forms import BookForm

from .models import Book

# , User, Librarian
# , UserForm, LibrarianForm 

# Create your views here.
@login_required
def home(request):
    books = Book.objects.all().order_by("-id")

    context = {
        "books": books,
        "total_books": Book.objects.count(),
    }

    return render(request, "home.html", context)

def add_book(requests):
    if requests.method == "POST":
        form = BookForm(requests.POST)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm()

    return render(requests, "add_book.html", {
        "form": form,
        "total_books": Book.objects.count()
    })



def book_list(request):

    query = request.GET.get("q", "").strip()

    books = Book.objects.all()

    if query:
        books = books.filter(
            Q(Title__icontains=query) |
            Q(Author__icontains=query) |
            Q(ISBN__icontains=query) |
            Q(Publication_year__icontains=query) |
            Q(Summary__icontains=query)
        )

    books = books.order_by("-id")

    context = {
        "books": books,
        "total_books": Book.objects.count(),
        "search_query": query,
        "result_count": books.count(),
    }

    return render(request, "book_list.html", context)





def remove_book(requests, pk):
    book = get_object_or_404(Book, pk=pk)
    if requests.method == "POST":
        book.delete()
        return redirect("book_list")
    
    return render(requests, "remove_book.html", {
        "book": book,
        "total_books": Book.objects.count()
    })