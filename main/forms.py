from django import forms
from main.models import Query


class ContactForm(forms.ModelForm):
    class Meta:
        model = Query
        exclude = ["created_at", "ip_address"]
        
        # TextInput -> html (input type="text" class="w-full text-sm px-4 py-2.5 border outline-none focus:ring-0 transition-colors" )
        # EmailInput -> html (input type="email")
        widgets = {
            'full_name': forms.TextInput(attrs={'class': "w-full text-sm px-4 py-2.5 border outline-none focus:ring-0 transition-colors"}),
            'email': forms.EmailInput(attrs={'class': "w-full text-sm px-4 py-2.5 border outline-none focus:ring-0 transition-colors"}),
            'subject': forms.TextInput(attrs={'class': "w-full text-sm px-4 py-2.5 border outline-none focus:ring-0 transition-colors"}),
            'message': forms.Textarea(attrs={'class': "w-full text-sm px-4 py-2.5 border outline-none focus:ring-0 transition-colors"}),
        }
    
    def __init__(self, *args, **kwargs):
        self.request = kwargs.pop('request', None)
        super().__init__(*args, **kwargs)
        
    def clean_full_name(self):
        cleaned_full_name = self.cleaned_data.get("full_name")
        if len(cleaned_full_name.split()) < 2:
            raise forms.ValidationError("Please enter your full name (first and last name).")
        return cleaned_full_name
        
    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get("email")
        full_name = cleaned_data.get("full_name")

        if email and full_name:
            # e.g. John Doe -> jdoe, johndoe, john.doe
            first_name = full_name.split()[0].lower()
            last_name = full_name.split()[1].lower()
            email_prefix = email.split("@")[0].lower()

            if first_name not in email_prefix and last_name not in email_prefix:
                raise forms.ValidationError("Email address must contain your first or last name.")

        return cleaned_data        
    
    
    def save(self, commit=True):
        # django (data) -> DB (data) -> DB (commit)
        instance = super().save(commit=False)
        
        if self.request:
            instance.ip_address = self.request.META.get('REMOTE_ADDR')
        
        if commit:
            instance.save()
        
        return instance