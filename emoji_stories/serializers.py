from rest_framework import serializers
from .models import EmojiStory, Translation
import json


class EmojiStorySerializer(serializers.ModelSerializer):
    emoji_sequence = serializers.ListField(
        child=serializers.CharField(max_length=10),
        min_length=1,
        max_length=50,
        help_text="Array of emoji characters"
    )

    class Meta:
        model = EmojiStory
        fields = ['id', 'emoji_sequence', 'translation', 'author_nickname', 'likes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'translation', 'likes', 'created_at', 'updated_at']

    def validate_author_nickname(self, value):
        if len(value.strip()) == 0:
            raise serializers.ValidationError("Author nickname cannot be empty.")
        return value.strip()

    def to_internal_value(self, data):
        # Convert emoji_sequence from list to JSON string for storage
        if 'emoji_sequence' in data:
            emoji_list = data['emoji_sequence']
            data = data.copy()
            data['emoji_sequence'] = json.dumps(emoji_list)
        return super().to_internal_value(data)

    def to_representation(self, instance):
        # Convert emoji_sequence from JSON string to list for API response
        data = super().to_representation(instance)
        if instance.emoji_sequence:
            try:
                data['emoji_sequence'] = json.loads(instance.emoji_sequence)
            except json.JSONDecodeError:
                data['emoji_sequence'] = []
        return data


class EmojiStoryCreateSerializer(serializers.ModelSerializer):
    emoji_sequence = serializers.ListField(
        child=serializers.CharField(max_length=10),
        min_length=1,
        max_length=50,
        help_text="Array of emoji characters"
    )
    author_nickname = serializers.CharField(
        min_length=1,
        max_length=50,
        help_text="Author's nickname"
    )

    class Meta:
        model = EmojiStory
        fields = ['emoji_sequence', 'author_nickname']

    def validate_author_nickname(self, value):
        if len(value.strip()) == 0:
            raise serializers.ValidationError("Author nickname cannot be empty.")
        return value.strip()

    def to_internal_value(self, data):
        # Convert emoji_sequence from list to JSON string for storage
        if 'emoji_sequence' in data:
            emoji_list = data['emoji_sequence']
            data = data.copy()
            data['emoji_sequence'] = json.dumps(emoji_list)
        return super().to_internal_value(data)


class EmojiStoryUpdateSerializer(serializers.ModelSerializer):
    emoji_sequence = serializers.ListField(
        child=serializers.CharField(max_length=10),
        min_length=1,
        max_length=50,
        required=False,
        help_text="Array of emoji characters"
    )
    author_nickname = serializers.CharField(
        min_length=1,
        max_length=50,
        required=False,
        help_text="Author's nickname"
    )

    class Meta:
        model = EmojiStory
        fields = ['emoji_sequence', 'author_nickname']

    def validate_author_nickname(self, value):
        if value is not None and len(value.strip()) == 0:
            raise serializers.ValidationError("Author nickname cannot be empty.")
        return value.strip() if value else value

    def to_internal_value(self, data):
        # Convert emoji_sequence from list to JSON string for storage
        if 'emoji_sequence' in data:
            emoji_list = data['emoji_sequence']
            data = data.copy()
            data['emoji_sequence'] = json.dumps(emoji_list)
        return super().to_internal_value(data)


class TranslationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Translation
        fields = ['id', 'story_id', 'translation', 'votes', 'created_at']
        read_only_fields = ['id', 'votes', 'created_at']

    def validate_translation(self, value):
        if len(value.strip()) == 0:
            raise serializers.ValidationError("Translation cannot be empty.")
        return value.strip()


class TranslationCreateSerializer(serializers.ModelSerializer):
    story_id = serializers.CharField(help_text="Story ID this translation belongs to")
    translation = serializers.CharField(
        min_length=1,
        max_length=500,
        help_text="Translation text"
    )

    class Meta:
        model = Translation
        fields = ['story_id', 'translation']

    def validate_translation(self, value):
        if len(value.strip()) == 0:
            raise serializers.ValidationError("Translation cannot be empty.")
        return value.strip()