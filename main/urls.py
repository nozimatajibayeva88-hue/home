from django.urls import path
from.views import home, announcement_add, announcement_by_category, announcement_detail, update_announcement, delete_announcement

urlpatterns = [
    path('', home, name='home'),
    path('announcement/<int:pk>/', announcement_detail, name='announcement_detail'),
    path('category/<int:pk>/', announcement_by_category, name='announcement_by_category'),
    path('add/', announcement_add, name='add_announcement'),
    path('update/<int:pk>/', update_announcement, name='update_announcement'),
    path('delete/<int:pk>/', delete_announcement, name='delete_announcement'),
]