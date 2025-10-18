from twilio.rest import Client
import time
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ----------------------------
# Twilio Configuration
# ----------------------------
TWILIO_SID = os.getenv('TWILIO_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_NUMBER = os.getenv('TWILIO_NUMBER')
AGENT_NUMBER = os.getenv('AGENT_NUMBER')
CUSTOMER_NUMBER = os.getenv('CUSTOMER_NUMBER')
WEBHOOK_URL = os.getenv('WEBHOOK_URL', 'https://zona-nonexpendable-dismally.ngrok-free.dev/webhook/twilio/h')

client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)

# ----------------------------
# Step 1: Initiate call to customer with minimal TwiML
# ----------------------------
twiml = "<Response></Response>"  # empty TwiML to activate call

call = client.calls.create(
    to=CUSTOMER_NUMBER,
    from_=TWILIO_NUMBER,
    twiml=twiml,  # directly pass empty TwiML
    status_callback=WEBHOOK_URL,
    status_callback_event=['initiated', 'ringing', 'answered', 'completed']
)

print(f"Call initiated. SID: {call.sid}")

# ----------------------------
# Step 2: Wait until customer answers
# ----------------------------
print("Waiting for customer to answer...")
while True:
    c = client.calls(call.sid).fetch()
    if c.status == 'in-progress':
        print("Customer answered!")
        break
    elif c.status in ['completed', 'busy', 'failed', 'no-answer']:
        print(f"Call ended or failed with status: {c.status}")
        exit()
    time.sleep(2)

# ----------------------------
# Step 3: Bridge customer to agent
# ----------------------------
dial_twiml = f"""
<Response>
    <Dial callerId="{TWILIO_NUMBER}">
        <Number>{AGENT_NUMBER}</Number>
    </Dial>
</Response>
"""

updated_call = client.calls(call.sid).update(twiml=dial_twiml)
print(f"Call bridged to agent. SID: {updated_call.sid}")

print("Customer and Agent are now connected directly.")
