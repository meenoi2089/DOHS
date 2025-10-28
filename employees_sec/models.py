from django.db import models
from django.utils import timezone

class EmployeeModel(models.Model):
    name = models.CharField(max_length=20, verbose_name='Name (なまえ)')
    birthday = models.DateField(verbose_name='Birthday (たんじょうび)', default=timezone.now)
    street = models.CharField(max_length=200, verbose_name='Street (通り)')
    city = models.CharField(max_length=200, verbose_name='City  (市)')
    phone = models.CharField(max_length=20, verbose_name='Phone (電話)')
    salary = models.CharField(max_length=50, verbose_name=' Salary (給料)')
    rank = models.CharField(max_length=50, verbose_name='Rank (ランク)')