from django.utils import timezone
from .models import Student

def reset_monthly_credits():
    now = timezone.now()
    for student in Student.objects.all():
        # Calculate unused credits
        unused = 100 - student.monthly_sent_credits
        carry_forward = min(unused, 50) if unused > 0 else 0
        student.credit_balance = 100 + carry_forward  # Reset + carry-forward
        student.monthly_sent_credits = 0
        student.last_reset = now
        student.save()