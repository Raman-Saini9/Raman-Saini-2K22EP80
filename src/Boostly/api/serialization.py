from rest_framework import serializers
from .models import Student, Recognition, Endorsement, Redemption, CarryForward


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'credit_balance', 'monthly_sent_credits', 'last_reset']

class RecognitionSerializer(serializers.ModelSerializer):
    sender = serializers.StringRelatedField()
    receiver = serializers.StringRelatedField()

    class Meta:
        model = Recognition
        fields = ['id', 'sender', 'receiver', 'amount', 'timestamp']

class EndorsementSerializer(serializers.ModelSerializer):
    recognition = RecognitionSerializer()
    endorser = serializers.StringRelatedField()

    class Meta:
        model = Endorsement
        fields = ['id', 'recognition', 'endorser', 'timestamp']

class RedemptionSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField()

    class Meta:
        model = Redemption
        fields = ['id', 'student', 'amount', 'value_in_rupees', 'timestamp']

class CarryForwardSerializer(serializers.ModelSerializer):
    student = serializers.StringRelatedField()

    class Meta:
        model = CarryForward
        fields = ['id', 'student', 'carry_forward_amount', 'month']
