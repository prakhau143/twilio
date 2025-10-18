from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse
from twilio.twiml.voice_response import VoiceResponse
from .models import CallLog, CallEvent

@csrf_exempt
def twilio_webhook(request):
    """
    Receives Twilio POST requests and logs call details + events.
    """
    if request.method == "POST":
        call_sid = request.POST.get('CallSid')
        from_number = request.POST.get('From')
        to_number = request.POST.get('To')
        call_status = request.POST.get('CallStatus')
        direction = request.POST.get('Direction')
        duration = request.POST.get('CallDuration')

        # Update or create CallLog
        call_log, _ = CallLog.objects.update_or_create(
            sid=call_sid,
            defaults={
                'from_number': from_number,
                'to_number': to_number,
                'direction': direction,
                'current_status': call_status,
                'duration': duration
            }
        )

        # Save event
        payload = {k: v for k, v in request.POST.items()}
        CallEvent.objects.create(
            call=call_log,
            event=call_status or "unknown",
            raw_payload=payload
        )

        # Simple TwiML response (required by Twilio)
        response = VoiceResponse()
        response.say("Webhook received successfully.", voice='alice')
        return HttpResponse(str(response), content_type='text/xml')

    return HttpResponse("Only POST requests allowed.", status=405)
