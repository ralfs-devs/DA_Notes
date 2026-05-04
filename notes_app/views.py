from rest_framework import viewsets
from .serializers import NotesSerializer
from notes_app.models import Notes
# Create your views here.


class NotesViewSet(viewsets.ModelViewSet):  
    queryset = Notes.objects.all()  
    serializer_class = NotesSerializer
             