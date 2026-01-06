from django import forms
from .models import Request, ODProof

class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = [
            'request_type',
            'event_name',
            'from_date',
            'to_date',
            'reason',
        ]

class ODProofForm(forms.ModelForm):
    class Meta:
        model = ODProof
        fields = ['file']
