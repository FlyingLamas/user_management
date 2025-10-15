# This file was created because we wanted to reset passwords using email.
# This file helps in requesting an email address during registration.


from django.contrib.auth.forms import UserCreationForm

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ("email",)


# In your newly created forms.py file, you’re creating a CustomUserCreationForm that extends Django’s UserCreationForm. The
# inner class Meta keeps additional information about the form and, in this case, extends UserCreationForm.Meta, so almost
# everything from Django’s form will be reused.