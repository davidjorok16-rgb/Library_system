from django import forms
from .models import Book

# User, Librarian

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = '__all__'


# class UserForm(forms.ModelForm):
#     class Meta:
#         model = User
#         fields = '__all__'

# class LibrarianForm(forms.ModelForm):
#     class Meta:
#         model = Librarian
#         fields = '__all__'



