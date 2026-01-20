from django.db import models

class adminModel(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    pwd = models.CharField(max_length=50)
    role = models.CharField(max_length=20)
    # about = models.BooleanField()
    # contact = models.BooleanField()
    opt = models.CharField(max_length=100)

    class Meta:
        db_table = "adminUsers"
