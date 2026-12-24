from django.contrib import admin
from .models import Book


# , User, Librarian
# Register your models here.
@admin.register(Book)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("Title",)
    search_fields = ("Title",)

# @admin.register(User)
# class ProjectAdmin(admin.ModelAdmin):
#     list_display = ("Name",)
#     search_fields = ("Name",)

# @admin.register(Librarian)
# class ProjectAdmin(admin.ModelAdmin):
#     list_display = ("Username",)
#     search_fields = ("Username",)