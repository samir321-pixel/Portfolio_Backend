from django.db import models


# Create your models here.
class viewers(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=300, null=True, blank=True)
    email = models.EmailField(max_length=200, null=True, blank=True)
    message = models.TextField()
    subject = models.TextField()

    def __str__(self):
        return "{}{}".format(self.name, self.id)
