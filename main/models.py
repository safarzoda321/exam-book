from django.db import models



class Author(models.Model):
    first_name = models.CharField( max_length=100)
    last_name = models.CharField( max_length=100)
    birth = models.CharField( max_length=50)

    def __str__(self):
        return self.first_name


    
class Book(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    pages = models.IntegerField()
    price = models.DecimalField( max_digits=10, decimal_places=2)
    author = models.ForeignKey(Author, verbose_name=("books"), on_delete=models.CASCADE)

    def __str__(self):
        return self.title
