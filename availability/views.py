from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from reservations.models import Reservation
from rooms.models import Room
from .serializers import AvailableRoomSerializer
from datetime import datetime

class CheckAvailabilityView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        check_in = request.query_params.get('check_in')
        check_out = request.query_params.get('check_out')
        room_type = request.query_params.get('room_type')

        if not check_in or not check_out:
            return Response({"error": "Check-in and check-out dates are required."}, status=400)
        
        try:
            check_in = datetime.strptime(check_in, "%Y-%m-%d").date()
            check_out = datetime.strptime(check_out, "%Y-%m-%d").date()
        except ValueError:
            return Response({"error": "Invalid date format. Use YYYY-MM-DD."}, status=400)

        if check_in >= check_out:
            return Response({"error": "Check-out date must be after check-in date."}, status=400)

        reserved_rooms = Reservation.objects.filter(
            check_in__lt=check_out,
            check_out__gt=check_in
        ).values_list('room_id', flat=True)

        available_rooms = Room.objects.exclude(id__in=reserved_rooms).filter(is_available=True)

        if room_type:
            available_rooms = available_rooms.filter(room_type__id=room_type)

        serializer = AvailableRoomSerializer(available_rooms, many=True)
        return Response(serializer.data)
