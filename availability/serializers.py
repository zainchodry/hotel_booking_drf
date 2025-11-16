from rest_framework import serializers
from rooms.models import Room
from rooms.serializers import RoomSerializer

class AvailableRoomSerializer(RoomSerializer):
    class Meta(RoomSerializer.Meta):
        fields = RoomSerializer.Meta.fields
