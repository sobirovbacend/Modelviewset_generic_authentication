from .views import *
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
router1 = DefaultRouter()
router1.register(r'news',NewsView)
router2 = DefaultRouter()
router2.register(r'category',CategoryView)
router3 = DefaultRouter()
router3.register(r'comment',CommentView)


urlpatterns = [
    path('',include(router1.urls)),
    path('',include(router2.urls)),
    path('',include(router3.urls)),

    path('api-token-auth/', obtain_auth_token)
]