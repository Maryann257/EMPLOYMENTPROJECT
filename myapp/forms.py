from django import forms


class EmployeeRegistrationForm(forms.Form):
    fname = forms.CharField(max_length=100, label="First name")
    lname = forms.CharField(max_length=100, label="Last name")
    email = forms.EmailField(label="Email address")
    mobile = forms.CharField(max_length=15, label="Mobile")
    country = forms.CharField(max_length=100, required=False, label="Country")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirm password")

    def clean(self):
        cleaned = super().clean()
        password = cleaned.get("password")
        confirm = cleaned.get("confirm_password")
        if password and confirm and password != confirm:
            raise forms.ValidationError("Password and Confirm Password must match.")
        return cleaned


class EmployerRegistrationForm(forms.Form):
    company_name = forms.CharField(max_length=150, label="Company name")
    contact_name = forms.CharField(max_length=100, label="Contact person")
    email = forms.EmailField(label="Email address")
    phone = forms.CharField(max_length=15, label="Phone")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirm password")

    def clean(self):
        cleaned = super().clean()
        password = cleaned.get("password")
        confirm = cleaned.get("confirm_password")
        if password and confirm and password != confirm:
            raise forms.ValidationError("Password and Confirm Password must match.")
        return cleaned
