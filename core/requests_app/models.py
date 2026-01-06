from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Request(models.Model):
    REQUEST_TYPES = (
        ('od', 'On Duty'),
        ('leave', 'Leave'),
        ('permission', 'Permission'),
    )

    STATUS_CHOICES = (
        ('pending_counsellor', 'Pending Counsellor'),
        ('pending_staff', 'Pending Staff'),
        ('pending_hod', 'Pending HOD'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    student = models.ForeignKey(User, on_delete=models.CASCADE)
    request_type = models.CharField(max_length=20, choices=REQUEST_TYPES)
    event_name = models.CharField(max_length=200, blank=True)
    reason = models.TextField()
    from_date = models.DateField()
    to_date = models.DateField()
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending_counsellor')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.request_type}"
class ODProof(models.Model):
    request = models.ForeignKey(Request, on_delete=models.CASCADE, related_name='proofs')
    file = models.FileField(upload_to='od_proofs/')
