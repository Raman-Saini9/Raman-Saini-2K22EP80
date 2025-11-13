from django.shortcuts import render
from django.db import models
from rest_framework.views import APIView
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Endorsement, Recognition, Student, Redemption
from .serialization import RecognitionSerializer, EndorsementSerializer , RedemptionSerializer

class RecognitionCreateView(generics.CreateAPIView):
    serializer_class = RecognitionSerializer

    def create(self, request, *args, **kwargs):
        sender = Student.objects.get(id=request.data['sender'])
        receiver = Student.objects.get(id=request.data['receiver'])
        amount = int(request.data['amount'])

        if sender == receiver:
            return Response({"error": "Cannot send credits to self."}, status=status.HTTP_400_BAD_REQUEST)
        if sender.credit_balance < amount:
            return Response({"error": "Insufficient credits."}, status=status.HTTP_400_BAD_REQUEST)
        if sender.monthly_sent_credits + amount > 100:
            return Response({"error": "Monthly sending limit exceeded."}, status=status.HTTP_400_BAD_REQUEST)

        # Update balances
        sender.credit_balance -= amount
        sender.monthly_sent_credits += amount
        sender.save()

        receiver.credit_balance += amount
        receiver.save()

        recognition = Recognition.objects.create(sender=sender, receiver=receiver, amount=amount)
        serializer = self.get_serializer(recognition)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class EndorsementCreateView(generics.CreateAPIView):
    serializer_class = EndorsementSerializer

    def create(self, request, *args, **kwargs):
        recognition = Recognition.objects.get(id=request.data['recognition'])
        endorser = Student.objects.get(id=request.data['endorser'])

        if Endorsement.objects.filter(recognition=recognition, endorser=endorser).exists():
            return Response({"error": "Already endorsed."}, status=status.HTTP_400_BAD_REQUEST)

        endorsement = Endorsement.objects.create(recognition=recognition, endorser=endorser)
        serializer = self.get_serializer(endorsement)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
class RedemptionCreateView(generics.CreateAPIView):
    serializer_class = RedemptionSerializer

    def create(self, request, *args, **kwargs):
        student = Student.objects.get(id=request.data['student'])
        amount = int(request.data['amount'])

        if student.credit_balance < amount:
            return Response({"error": "Not enough credits."}, status=status.HTTP_400_BAD_REQUEST)

        value_in_rupees = amount * 5
        student.credit_balance -= amount
        student.save()

        redemption = Redemption.objects.create(student=student, amount=amount, value_in_rupees=value_in_rupees)
        serializer = self.get_serializer(redemption)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class LeaderboardView(APIView):
    def get(self, request, limit=10):
        # Rank by total credits received
        students = Student.objects.all()
        leaderboard = []
        for student in students:
            total_credits = Recognition.objects.filter(receiver=student).aggregate(models.Sum('amount'))['amount__sum'] or 0
            recognition_count = Recognition.objects.filter(receiver=student).count()
            endorsement_count = Endorsement.objects.filter(recognition__receiver=student).count()
            leaderboard.append({
                'student_id': student.id,
                'name': student.name,
                'total_credits': total_credits,
                'recognition_count': recognition_count,
                'endorsement_count': endorsement_count,
            })
        # Sort and apply limit
        leaderboard.sort(key=lambda x: (-x['total_credits'], x['student_id']))
        return Response(leaderboard[:limit])


