from django.db import models


# Create your models here.
class Contact(models.Model):
    fname=models.CharField(max_length=100)
    email=models.EmailField(blank=True, null=True)
    msg=models.TextField(blank=True, null=True)
    created_at=models.TimeField(auto_now=True)
    
def __str__(self):
    return f"{self.fname} : {self.email} : {self.msg}"


#register