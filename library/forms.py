from django import forms
from .models import Book, BorrowLog

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'

class BorrowLogForm(forms.ModelForm):
    class Meta:
        model = BorrowLog
        fields = ['borrower_name', 'quantity']