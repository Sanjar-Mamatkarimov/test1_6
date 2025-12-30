from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied
from .models import Comment
from .serializers import CommentSerializer

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer

    def get_queryset(self):
        return Comment.objects.filter(article_id=self.kwargs['article_id'])

    def perform_create(self, serializer):
        serializer.save(
            author=self.request.user,
            article_id=self.kwargs['article_id']
        )

    def get_permissions(self):
        if self.action == 'create':
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]

    def check_object_permissions(self, request, obj):
        if self.action in ('update', 'partial_update', 'destroy'):
            if (
                obj.author != request.user
                and request.user.role != 'moderator'
            ):
                raise PermissionDenied()