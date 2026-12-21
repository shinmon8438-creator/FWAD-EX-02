from django.db import models

class BankLoan(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    loan_no = models.IntegerField()
    loan_name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    phone_no = models.CharField(max_length=15)
    loan_amount = models.IntegerField()
    interest_rate = models.FloatField()

    def __str__(self):
        return self.name