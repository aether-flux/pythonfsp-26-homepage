from django.db import models

class aboutTable(models.Model):
    heading = models.CharField(max_length=50)
    description = models.CharField(max_length=100)

    class Meta:
        db_table = "about"

class reviews(models.Model):
    name = models.CharField(max_length=50)
    review = models.CharField(max_length=100)

    class Meta:
        db_table = "reviews"

class student(models.Model):
    name = models.CharField(max_length=50)
    dept = models.CharField(max_length=20)
    address = models.CharField(max_length=100)
    pincode = models.IntegerField()
    city = models.CharField(max_length=20)
    state = models.CharField(max_length=20)
    phno = models.IntegerField()
    email = models.EmailField()

    class Meta:
        db_table = "student"
