from django.db import models
from django.core.validators import MaxValueValidator,MinValueValidator
# Create your models here.
class Student(models.Model):
    sname=models.CharField(max_length=255)
    subject=models.CharField(max_length=255)
    mark=models.IntegerField(validators=[MaxValueValidator(100),MinValueValidator(0)])
    log=models.DateTimeField(auto_now=True)
