from django.db import models


class Project(models.Model): 
    name = models.CharField(max_length=100)
    description = models.TextField()
    my_role = models.CharField(max_length=100)
    
    
class Skill(models.Model):
    name = models.CharField(max_length=80)