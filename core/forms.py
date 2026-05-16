from django import forms

class EventForm(forms.Form):
    title_form = forms.CharField(
        max_length=100, 
        required=True, 
        label="Title", 
        widget=forms.TextInput(attrs={"placeholder": "Title", "class": "validate "})
    )
    date_form = forms.DateField(
        required=True, 
        label="Date", 
        widget=forms.DateInput(attrs={"placeholder": "YYYY-MM-DD", "type": "date", "class": "validate"})
    )

    def clean_title_form(self):
        data = self.cleaned_data.get("title_form") or ""
        if len(data) < 5:
            raise forms.ValidationError("Title must be at least 5 characters long")
        return data

class EmailForm(forms.Form):
    email = forms.EmailField(
        required=True, 
        label="Email", 
        widget=forms.EmailInput(attrs={"placeholder": "Email", "class": "validate"})
    )
