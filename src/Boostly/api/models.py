from django.db import models
from django.utils import timezone

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    credit_balance = models.IntegerField(default=100)
    monthly_sent_credits = models.IntegerField(default=0)
    last_reset = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

class Recognition(models.Model):
    sender = models.ForeignKey(Student, related_name='sent_recognitions', on_delete=models.CASCADE)
    receiver = models.ForeignKey(Student, related_name='received_recognitions', on_delete=models.CASCADE)
    amount = models.PositiveIntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} -> {self.receiver} ({self.amount})"

class Endorsement(models.Model):
    recognition = models.ForeignKey(Recognition, related_name='endorsements', on_delete=models.CASCADE)
    endorser = models.ForeignKey(Student, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('recognition', 'endorser')

    def __str__(self):
        return f"Endorsement by {self.endorser} on {self.recognition}"

class Redemption(models.Model):
    student = models.ForeignKey(Student, related_name='redemptions', on_delete=models.CASCADE)
    amount = models.PositiveIntegerField()
    value_in_rupees = models.PositiveIntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} redeemed {self.amount} ({self.value_in_rupees}₹)"

class CarryForward(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    carry_forward_amount = models.PositiveIntegerField(default=0)
    month = models.DateField()

    def __str__(self):
        return f"{self.student} carry forward {self.carry_forward_amount} to {self.month}"

