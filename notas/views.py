import os
from datetime import datetime

from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.files.base import ContentFile

from .models import Nota, AudioNota
from .forms import NotaForm

from gtts import gTTS
from pydub import AudioSegment
import speech_recognition as sr


# Lista todas as notas
def lista_notas(request):
    notas = Nota.objects.all().order_by('-id')
    return render(request, 'notas/lista.html', {'notas': notas})


# Detalhe de uma nota específica
def detalhe_nota(request, pk):
    nota = get_object_or_404(Nota, pk=pk)
    return render(request, 'notas/detalhe.html', {'nota': nota})


# Adiciona uma nova nota
def adicionar_nota(request):
    if request.method == 'POST':
        form = NotaForm(request.POST, request.FILES)
        if form.is_valid():
            nota = form.save(commit=False)

            audio_file = request.FILES.get('audio_input')
            gerar_audio = form.cleaned_data.get('gerar_audio')

            if audio_file:
                # Converte áudio de voz em texto
                recognizer = sr.Recognizer()
                temp_path = os.path.join(settings.MEDIA_ROOT, 'temp_audio.wav')

                # Converte para WAV
                audio = AudioSegment.from_file(audio_file)
                audio.export(temp_path, format="wav")

                with sr.AudioFile(temp_path) as source:
                    audio_data = recognizer.record(source)
                    try:
                        texto = recognizer.recognize_google(audio_data, language="pt-PT")
                        nota.conteudo = texto
                    except sr.UnknownValueError:
                        messages.warning(request, "Não foi possível entender o áudio.")
                    except sr.RequestError:
                        messages.error(request, "Erro ao conectar ao serviço de reconhecimento de voz.")

            nota.save()

            # Salva o áudio original (voz)
            if audio_file:
                AudioNota.objects.create(nota=nota, arquivo=audio_file, origem='voz')

            # Gera áudio com gTTS (gerado)
            if gerar_audio and nota.conteudo.strip():
                tts = gTTS(nota.conteudo, lang='pt')
                tts_path = f"audios/{nota.pk}_gerado.mp3"
                full_path = os.path.join(settings.MEDIA_ROOT, tts_path)
                tts.save(full_path)

                with open(full_path, 'rb') as f:
                    content = ContentFile(f.read())
                    AudioNota.objects.create(nota=nota, arquivo=content, origem='gerado')

            messages.success(request, "Nota salva com sucesso!")
            return redirect('notas:detalhe', pk=nota.pk)
    else:
        form = NotaForm()

    return render(request, 'notas/formulario.html', {'form': form})


# Edita uma nota existente
def editar_nota(request, pk):
    nota = get_object_or_404(Nota, pk=pk)
    if request.method == 'POST':
        form = NotaForm(request.POST, instance=nota)
        if form.is_valid():
            form.save()
            return redirect('notas:detalhe', pk=pk)
    else:
        form = NotaForm(instance=nota)
    return render(request, 'notas/editar.html', {'form': form})


# Exclui uma nota
def excluir_nota(request, pk):
    nota = get_object_or_404(Nota, pk=pk)
    nota.delete()
    return redirect('notas:lista')
   


# Regenera o áudio de uma nota usando gTTS
def regenerar_audio(request, pk):
    nota = get_object_or_404(Nota, pk=pk)

    tts = gTTS(text=nota.conteudo, lang='pt')
    filename = f"nota_{nota.pk}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp3"
    filepath = os.path.join(settings.MEDIA_ROOT, 'audios', filename)

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    tts.save(filepath)

    # Salvar novo áudio como AudioNota (origem 'gerado')
    with open(filepath, 'rb') as f:
        content = ContentFile(f.read())
        AudioNota.objects.create(nota=nota, arquivo=content, origem='gerado')

    messages.success(request, "Áudio regenerado com sucesso!")
    return redirect('notas:detalhe', pk=pk)
