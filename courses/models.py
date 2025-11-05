from django.db import models
class Course(models.Model):
    title = models.CharField(max_length=200)
    instructor = models.CharField(max_length=100)
    seats = models.IntegerField(default=30)
    start_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title

# Create your models here.
