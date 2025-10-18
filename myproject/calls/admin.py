from django.contrib import admin
from .models import CallLog, CallEvent

@admin.register(CallLog)
class CallLogAdmin(admin.ModelAdmin):
    list_display = ('sid', 'from_number', 'to_number', 'current_status', 'duration', 'updated_at')

@admin.register(CallEvent)
class CallEventAdmin(admin.ModelAdmin):
    list_display = ('call', 'event', 'timestamp')