from django.urls import path
from . import views
from . import views_fbv

app_name = "students"

urlpatterns = [
    # --- CBV routes (primary) ---
    path("", views.StudentListView.as_view(), name="student-list"),
    path("student/<int:pk>/", views.StudentDetailView.as_view(), name="student-detail"),
    path("student/add/", views.StudentCreateView.as_view(), name="student-add"),
    path("student/<int:pk>/edit/", views.StudentUpdateView.as_view(), name="student-edit"),
    path("student/<int:pk>/delete/", views.StudentDeleteView.as_view(), name="student-delete"),

    # --- FBV routes (optional demo) ---
    path("fbv/", views_fbv.student_list, name="fbv-student-list"),
    path("fbv/<int:pk>/", views_fbv.student_detail, name="fbv-student-detail"),
    path("fbv/add/", views_fbv.student_create, name="fbv-student-add"),
    path("fbv/<int:pk>/edit/", views_fbv.student_update, name="fbv-student-edit"),
    path("fbv/<int:pk>/delete/", views_fbv.student_delete, name="fbv-student-delete"),
]
