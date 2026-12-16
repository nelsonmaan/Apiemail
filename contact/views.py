import requests
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .forms import ContactForm
import json

@login_required
def contact_view(request):
    print("VIEW REACHED")
    print("user_id:",settings.EMAILJS_PUBLIC_KEY)
    print("accessToken:",settings.EMAILJS_PRIVATE_KEY)


    message_sent = False

    if request.method == 'POST':
        print("POST RECEIVED")

        form = ContactForm(request.POST)

        if form.is_valid():

            payload = {
                "service_id": settings.EMAILJS_SERVICE_ID,
                "template_id": settings.EMAILJS_TEMPLATE_ID,
                "user_id": settings.EMAILJS_PUBLIC_KEY,
                # Private Key for server-side access
                "accessToken": settings.EMAILJS_PRIVATE_KEY,
                "template_params": {
                    "from_name": form.cleaned_data['name'],
                    "from_email": form.cleaned_data['email'],
                    "subject": form.cleaned_data['subject'],
                    "message": form.cleaned_data['message']
                }
            }

                      

            print(json.dumps(payload, indent=4))
            
            response = requests.post(
                settings.EMAILJS_API_URL,
                json=payload
            )

            print(response.status_code)
            print(response.text)

            if response.status_code == 200:
                message_sent = True

    else:
        form = ContactForm()

    return render(
        request,
        'contact/contact.html',
        {
            'form': form,
            'message_sent': message_sent
        }
    )