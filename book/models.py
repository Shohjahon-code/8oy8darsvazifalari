from django.db import models



class Comment(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    is_sticker = models.BooleanField(default=True)
   

    def __str__(self):
        return self.name



class Book(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200)
    page = models.IntegerField()
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE,related_name='comments', releted_name = 'books')

    def __str__(self):
        return self.name




