from django.db import models
from django.urls import reverse

class Student(models.Model):
    name = models.CharField(max_length=120)
    roll_no = models.CharField(max_length=20, unique=True)
    course = models.CharField(max_length=120)
    age = models.PositiveIntegerField()

    class Meta:
        ordering = ["roll_no"]

    def __str__(self):
        return f"{self.roll_no} - {self.name}"

    def get_absolute_url(self):
        return reverse("students:student-detail", kwargs={"pk": self.pk})
