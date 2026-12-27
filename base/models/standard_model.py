from django.db import models

#create your models here

class DefaultStandardModel(models.Model):
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True


#simple is better than complex, medium + django, 