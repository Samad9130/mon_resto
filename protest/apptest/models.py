from django.db import models

# Create your models here.
class identite(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    problem = models.TextField()
    date_time = models.DateTimeField(auto_now_add=True)
    verify = models.BooleanField(default= False)
