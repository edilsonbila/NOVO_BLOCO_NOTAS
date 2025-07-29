from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

# Função de validação para o tamanho do arquivo de áudio
def validate_audio_size(value):
    max_size = 10 * 1024 * 1024  # 10 MB em bytes
    if value.size > max_size:
        raise ValidationError("O arquivo de áudio não pode ser maior que 10 MB.")
    return value

class Nota(models.Model):
    titulo = models.CharField(max_length=255)
    conteudo = models.TextField(blank=True)
    ultima_edicao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titulo

class AudioNota(models.Model):
    nota = models.ForeignKey(Nota, related_name='audios', on_delete=models.CASCADE)
    arquivo = models.FileField(
        upload_to='audios/',
        validators=[FileExtensionValidator(allowed_extensions=['mp3', 'wav', 'ogg']), validate_audio_size],
        blank=True,
        null=True
    )
    origem = models.CharField(max_length=20, choices=[('voz', 'Voz'), ('gerado', 'Gerado')])
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.origem.title()} - {self.nota.titulo}"
