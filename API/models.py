from django.db import models

class APIRequest(models.Model):
    id = models.AutoField(primary_key=True)
    question = models.TextField(blank=True, null=False)
    answer = models.TextField(blank=True, null=False)
    timestamp = models.DateTimeField(auto_now_add=True)



   