from django.db import models


class Project(models.Model): 
    name = models.CharField(max_length=100)
    description = models.TextField()
    my_role = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
    
    
class Skill(models.Model):
    name = models.CharField(max_length=80)
    
    
class Experience(models.Model):
    role = models.CharField(max_length=100)
    organization = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    
    
class Query(models.Model):
    full_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    subject = models.CharField(max_length=100)
    message = models.TextField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True)


class Tech(models.Model):
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
    
class ProjectTech(models.Model):
    project = models.ForeignKey("Project", on_delete=models.CASCADE)
    tech = models.ForeignKey("Tech", on_delete=models.CASCADE)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.project} - {self.tech}"
    
    class Meta:
        unique_together = ("project", "tech")