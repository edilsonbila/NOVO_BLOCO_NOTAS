from django import forms
from .models import Nota

class NotaForm(forms.ModelForm):
    audio_input = forms.FileField(required=False, label="Gravar ou Enviar Áudio (será convertido em texto)")
    gerar_audio = forms.BooleanField(required=False, label="Gerar áudio da nota escrita")

    class Meta:
        model = Nota
        fields = ['titulo', 'conteudo']
