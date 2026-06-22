from django.shortcuts import redirect, render,get_object_or_404
from .models import Book, BorrowLog
from .forms import BookForm, BorrowLogForm

# Create your views here.
def book_list(request):
    books = Book.objects.all()

    return render(request,'book_list.html',{'books': books})

def add_book(request):

    if request.method == 'POST':

        form = BookForm(request.POST)

        if form.is_valid():

            book = form.save()

            return redirect('book_list',)

    else:
        form = BookForm()

    return render(request,'book_form.html',{'form': form}
)


def edit_book(request, pk):

    book = Book.objects.get( pk=pk)

    if request.method == "POST":

        form = BookForm(
            request.POST,
            instance=book
        )

        if form.is_valid():
            form.save()

            return redirect('book_list')

    else:
        form = BookForm(instance=book)

    return render(request,'book_form.html',{'form': form})

def delete_book(request, pk):

    book = Book.objects.get(pk=pk)

    if request.method == "POST":
        book.delete()

        return redirect('book_list')

    return render(request,'confirm_delete.html',{'book': book}
)

def book_detail(request, pk):

    book = Book.objects.get(pk=pk)

    logs = book.borrow_logs.all()

    form = BorrowLogForm()

    return render(request,'book_detail.html',{
            'book': book,
            'logs': logs,
            'form': form
        }
    )

def issue_book(request, pk):

    book = Book.objects.get(pk=pk)

    if request.method == "POST":

        form = BorrowLogForm(request.POST)

        if form.is_valid():

            borrow = form.save(commit=False)

            quantity = borrow.quantity

            if quantity <= book.total_count:

                borrow.book = book

                borrow.save()

                book.total_count -= quantity

                book.save()

        return redirect('book_detail',pk=book.id)
    
def return_book(request, log_id):

    log = BorrowLog.objects.get(id=log_id)

    if not log.returned:

        book = log.book

        book.total_count += log.quantity

        book.save()

        log.returned = True

        log.save()

    return redirect('book_detail',pk=book.id)

