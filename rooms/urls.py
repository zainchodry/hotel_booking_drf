from django.urls import path
from .views import RoomTypeListCreateView, RoomTypeDetailView, RoomListCreateView, RoomDetailView

urlpatterns = [
    path('room-types/', RoomTypeListCreateView.as_view(), name='roomtype-list-create'),
    path('room-types/<int:pk>/', RoomTypeDetailView.as_view(), name='roomtype-detail'),
    path('rooms/', RoomListCreateView.as_view(), name='room-list-create'),
    path('rooms/<int:pk>/', RoomDetailView.as_view(), name='room-detail'),
]
