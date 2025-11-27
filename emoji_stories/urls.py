from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'stories', views.EmojiStoryViewSet, basename='emoji-story')

urlpatterns = [
    path('', views.index, name='index'),
    path('api/', include(router.urls)),
    path('api/translate-preview/', views.preview_translation, name='translate-preview'),
]