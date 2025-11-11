from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=100)
    def __str__(self):
        return self.name
    
class Feedback(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE,related_name='students')
    rating = models.IntegerField()
    comments = models.CharField(max_length=200, null=True,blank=True)
    created_at =models.DateField(auto_now=True)
    def __str__(self):
        return f"{self.student.name} - {self.rating}"