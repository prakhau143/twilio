# Twilio Auto Dialer

A Django-based auto dialer application using Twilio API to initiate calls and bridge customers with agents.

## Features

- Automated call initiation to customers
- Real-time call status monitoring
- Automatic bridging between customer and agent
- Webhook integration for call status updates
- Django admin interface for call management

## Prerequisites

- Python 3.8+
- Twilio Account (SID and Auth Token)
- ngrok (for webhook testing)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/prakhau143/twilio.git
cd twilio
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
   - Copy `.env.example` to `.env` in the `myproject` directory
   - Fill in your Twilio credentials and phone numbers

```bash
cp myproject/.env.example myproject/.env
```

5. Run migrations:
```bash
cd myproject
python manage.py migrate
```

6. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

## Configuration

Edit the `.env` file with your credentials:

```
TWILIO_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_NUMBER=your_twilio_phone_number
AGENT_NUMBER=agent_phone_number
CUSTOMER_NUMBER=customer_phone_number
WEBHOOK_URL=your_ngrok_webhook_url
```

## Usage

### Running the Django Server

```bash
cd myproject
python manage.py runserver
```

### Making a Call

Run the call script:

```bash
cd myproject
python call.py
```

### Setting up Webhooks

1. Start ngrok:
```bash
ngrok http 8000
```

2. Update the `WEBHOOK_URL` in your `.env` file with the ngrok URL

## Project Structure

```
twillio_auto dialer/
├── myproject/
│   ├── calls/              # Django app for call management
│   │   ├── models.py       # Call data models
│   │   ├── views.py        # Webhook handlers
│   │   └── urls.py         # URL routing
│   ├── myproject/          # Django project settings
│   │   ├── settings.py
│   │   └── urls.py
│   ├── call.py             # Main call script
│   └── manage.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Security Notes

- Never commit your `.env` file with real credentials
- Use environment variables for all sensitive data
- Rotate your Twilio credentials regularly
- Use HTTPS for webhook URLs in production

## License

MIT License
