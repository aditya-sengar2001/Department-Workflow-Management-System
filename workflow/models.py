from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    current_department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    status = models.CharField(
        max_length=20,
        default="Pending"
    )
    
    reminder_count = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title