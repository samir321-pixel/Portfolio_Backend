from django.db import models
from phone_field import PhoneField


# Create your models here.
class viewer(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=300, null=True, blank=True)
    email = models.EmailField(max_length=200, null=True, blank=True)
    message = models.TextField(null=True, blank=True)
    phone = PhoneField(blank=True, unique=False)
    subject = models.TextField(null=True, blank=True)
    date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "{}.{}".format(self.id, self.name)


class ViewerCounter(models.Model):
    count = models.IntegerField(default=0)
