from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import  action
from rest_framework.response import Response
from .serializers import *
from .models import *
from rest_framework.viewsets import ModelViewSet
from rest_framework.authentication import BasicAuthentication,TokenAuthentication
from .authentication import BearerTokenAuthentication


class CategoryView(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [BearerTokenAuthentication]
#
#
class NewsView(ModelViewSet):
    queryset = News.objects.all()
    serializer_class = NewsSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [BearerTokenAuthentication]
#
#
    @action(detail=True, methods=['POST'])
    def add_news(self,request,*args,**kwargs):
        news = self.get_object()
        categories = request.data.get('categories', [])
        news.category_id.add(*categories)
        news.save()
        serializer = NewsSerializer(news)
        return Response(serializer.data)


class CommentView(ModelViewSet):
    authentication_classes = [BearerTokenAuthentication]