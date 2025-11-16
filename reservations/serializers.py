from rest_framework import serializers
from .models import Reservation
from rooms.models import Room
from rooms.serializers import RoomSerializer

class ReservationSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    room_detail = RoomSerializer(source='room', read_only=True)
    room_id = serializers.PrimaryKeyRelatedField(queryset=Room.objects.all(), source='room', write_only=True)

    class Meta:
        model = Reservation
        fields = ['id', 'user', 'room_id', 'room_detail', 'check_in', 'check_out', 'created_at']

    def validate(self, attrs):
        room = attrs['room']
        check_in = attrs['check_in']
        check_out = attrs['check_out']

        if check_in >= check_out:
            raise serializers.ValidationError("Check-out date must be after check-in date.")

        overlapping = Reservation.objects.filter(
            room=room,
            check_in__lt=check_out,
            check_out__gt=check_in
        )
        if overlapping.exists():
            raise serializers.ValidationError("Room is already booked for these dates.")
        return attrs
