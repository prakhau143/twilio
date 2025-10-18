from django.db import models

class CallLog(models.Model):
    sid = models.CharField(max_length=64, unique=True)
    from_number = models.CharField(max_length=20, null=True, blank=True)
    to_number = models.CharField(max_length=20, null=True, blank=True)
    direction = models.CharField(max_length=20, null=True, blank=True)
    current_status = models.CharField(max_length=30, null=True, blank=True)
    duration = models.CharField(max_length=20, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.from_number} → {self.to_number} ({self.current_status})"

class CallEvent(models.Model):
    call = models.ForeignKey(CallLog, on_delete=models.CASCADE, related_name='events')
    event = models.CharField(max_length=64)  # ringing, in-progress, completed
    timestamp = models.DateTimeField(auto_now_add=True)
    raw_payload = models.JSONField(blank=True, null=True)

    def __str__(self):
        return f"{self.call.sid} - {self.event} @ {self.timestamp}"
