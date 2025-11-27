from rest_framework import status, viewsets
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import F
import json
import uuid

from .models import EmojiStory, Translation
from .serializers import (
    EmojiStorySerializer, 
    EmojiStoryCreateSerializer, 
    EmojiStoryUpdateSerializer,
    TranslationSerializer
)
from .translation_service import TranslationService


def index(request):
    """Render the main page"""
    context = {
        'page_title': 'Emoji Story Generator',
        'meta_description': 'Create magical stories with emojis and watch them come to life!',
    }
    return render(request, 'index.html', context)


class EmojiStoryViewSet(viewsets.ModelViewSet):
    queryset = EmojiStory.objects.all()
    translation_service = TranslationService()
    
    def get_serializer_class(self):
        if self.action == 'create':
            return EmojiStoryCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return EmojiStoryUpdateSerializer
        return EmojiStorySerializer
    
    def list(self, request):
        """Get stories with pagination and sorting"""
        skip = int(request.GET.get('skip', 0))
        limit = int(request.GET.get('limit', 20))
        popular = request.GET.get('popular', 'false').lower() == 'true'
        
        if popular:
            queryset = self.queryset.order_by('-likes')
        else:
            queryset = self.queryset.order_by('-created_at')
        
        stories = queryset[skip:skip + limit]
        serializer = self.get_serializer(stories, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, pk=None):
        """Get a specific story"""
        story = get_object_or_404(EmojiStory, id=pk)
        serializer = self.get_serializer(story)
        return Response(serializer.data)
    
    def create(self, request):
        """Create a new emoji story"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            # Get emoji sequence from validated data
            emoji_sequence_json = serializer.validated_data['emoji_sequence']
            emoji_sequence = json.loads(emoji_sequence_json)
            
            # Generate translation
            translation = self.translation_service.translate(emoji_sequence)
            
            # Create story
            story = EmojiStory.objects.create(
                id=str(uuid.uuid4()),
                emoji_sequence=emoji_sequence_json,
                translation=translation,
                author_nickname=serializer.validated_data['author_nickname'],
                likes=0
            )
            
            # Return full story data
            response_serializer = EmojiStorySerializer(story)
            return Response(response_serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def update(self, request, pk=None):
        """Update an emoji story"""
        story = get_object_or_404(EmojiStory, id=pk)
        serializer = self.get_serializer(story, data=request.data, partial=True)
        
        if serializer.is_valid():
            # If emoji sequence is being updated, regenerate translation
            if 'emoji_sequence' in serializer.validated_data:
                emoji_sequence_json = serializer.validated_data['emoji_sequence']
                emoji_sequence = json.loads(emoji_sequence_json)
                translation = self.translation_service.translate(emoji_sequence)
                serializer.validated_data['translation'] = translation
            
            serializer.save()
            
            # Return full story data
            response_serializer = EmojiStorySerializer(story)
            return Response(response_serializer.data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, pk=None):
        """Delete an emoji story"""
        story = get_object_or_404(EmojiStory, id=pk)
        
        # Delete associated translations
        Translation.objects.filter(story_id=pk).delete()
        
        story.delete()
        return Response({"detail": "Story deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    
    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        """Like an emoji story"""
        story = get_object_or_404(EmojiStory, id=pk)
        
        # Increment the like count atomically
        EmojiStory.objects.filter(id=pk).update(likes=F('likes') + 1)
        story.refresh_from_db()
        
        serializer = EmojiStorySerializer(story)
        return Response(serializer.data)


@api_view(['POST'])
def preview_translation(request):
    """Get a preview translation without saving the story"""
    emoji_sequence = request.data.get('emoji_sequence', [])
    
    if not emoji_sequence:
        return Response(
            {"detail": "Emoji sequence cannot be empty"}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    translation_service = TranslationService()
    
    if not translation_service.validate_emoji_sequence(emoji_sequence):
        return Response(
            {"detail": "Invalid emoji sequence"}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    translation = translation_service.translate(emoji_sequence)
    themes = translation_service.get_story_themes(emoji_sequence)
    
    return Response({
        "translation": translation,
        "themes": themes,
        "emoji_count": len(emoji_sequence),
    })
