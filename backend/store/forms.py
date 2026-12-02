# forms for contacts page
from django import forms
import re
from .models import ContactMessage, Order
from accounts.validators import validate_email_domain

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'topic', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'contact-input'
        self.fields['name'].widget.attrs['placeholder'] = 'Your name'
        self.fields['email'].widget.attrs['placeholder'] = 'Your email'
        self.fields['message'].widget.attrs['placeholder'] = 'How can we help?'

        self.fields['name'].error_messages['required'] = "Please enter your name."
        self.fields['email'].error_messages['required'] = "Please enter your email."
        self.fields['email'].error_messages['invalid'] = "That doesn't look like a valid email address."
        self.fields['message'].error_messages['required'] = "Please tell us how we can help."
                
    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        validate_email_domain(email)
        return email

    def clean_message(self):
        message = self.cleaned_data['message'].strip()
        if len(message) < 10:
            raise forms.ValidationError("Please write at least 10 characters so we can help properly.")
        return message

class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'email', 'phone', 'address', 'city', 'postal_code', 'notes']
        labels = {'full_name': 'Full name', 'postal_code': 'Postcode', 'notes': 'Delivery notes (optional)'}
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }

        AUTOCOMPLETE = {
            'full_name': 'name', 'email': 'email', 'phone': 'tel',
            'address': 'street-address', 'city': 'address-level2', 'postal_code': 'postal-code' 
        }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            for name, field in self.fields.items():
                field.widget.attrs['class'] = 'contact-input'
                if name in self.AUTOCOMPLETE:
                    field.widget.attrs['autocomplete'] = self.AUTOCOMPLETE[name]
            self.fields['full_name'].error_messages['required'] = "Please enter your full name."
            self.fields['email'].error_messages['required'] = "Please enter your email address."
            self.fields['phone'].error_messages['required'] = "Please enter a phone number for the courier."
            self.fields['address'].error_messages['required'] = "Please enter your delivery address."
            self.fields['city'].error_messages['required'] = "Please enter your city."
            self.fields['postal_code'].error_messages['required'] = "Please enter your postcode."

        def clean_phone(self):
            phone = self.cleaned_data['phone'].strip()
            digits = re.sub(r'\D', '', phone)

            if not re.fullmatch(r'[\d\s()+\-]+', phone) or not 7 <= len(digits) <= 15:
                raise forms.ValidationError("Enter a valid phone number, for example +44 7700 900123.")
            return phone

        def clean_email(self):
            email = self.cleaned_data['email'].strip().lower()
            validate_email_domain(email)
            return email