from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("roll_no", "name", "course", "age")
    search_fields = ("roll_no", "name", "course")
    list_filter = ("course",)
