from rest_framework import serializers
from .models import News, Category, Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['content', 'news', 'category', 'created_at']


class NewsSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, read_only=True)
    categories = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Category.objects.all(),
    )

    class Meta:
        model = News
        fields = ["title", "content", "bool", "categories", "comments"]
        read_only_fields = ['id']


    def create(self, validated_data):
        categories_data = validated_data.pop('categories', [])
        news = News.objects.create(**validated_data)
        news.categories.set(categories_data)
        return news


class CategorySerializer(serializers.ModelSerializer):
    news = NewsSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ["category_name", "news"]
        read_only_fields = ['id']