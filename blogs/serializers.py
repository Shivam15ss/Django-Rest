from rest_framework import serializers
from blogs.models import Blog , Comment

class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__' # ✅ This line is required now


class BlogSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True , read_only=True)
    class Meta:
        model = Blog
        fields = '__all__'  # ✅ This line is required now
    


