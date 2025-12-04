from django.db import models
from django.contrib.auth.models import User 


# Create your models here.
class Contact(models.Model):
    fname=models.CharField(max_length=100)
    email=models.EmailField(blank=True, null=True)
    msg=models.TextField(blank=True, null=True)
    created_at=models.TimeField(auto_now=True)
    
def __str__(self):
    return f"{self.fname} : {self.email} : {self.msg}"

#profile model
class Profile(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    bio=models.TextField(blank=True, null=True)
    profile_pic=models.ImageField(upload_to='profile_pics/', default='default.png')
    
def __str__(self):
    return f"{self.user.username} Profile"


#register