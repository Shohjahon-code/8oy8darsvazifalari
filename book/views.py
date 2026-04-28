from rest_framework.viewsets import ModelViewSet


from .models import Book, Comment
from .serializers import BookSerializer, CommentSerializer



class BookViewSet(ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    






class CommentViewSet(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

