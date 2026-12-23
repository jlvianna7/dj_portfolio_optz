####   Formulário de contato
from django import forms
from django_recaptcha.fields import ReCaptchaField
from django_recaptcha.widgets import ReCaptchaV2Checkbox

class ContatoForm(forms.Form):
    nome = forms.CharField(label='Nome', max_length=120)
    email = forms.EmailField(label='Email')
    assunto = forms.CharField(label='Assunto', max_length=120)
    mensagem = forms.CharField(label='Mensagem', widget=forms.Textarea)
    captcha = ReCaptchaField(widget=ReCaptchaV2Checkbox())