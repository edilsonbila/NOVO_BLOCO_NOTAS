from django.contrib import admin
from django.utils.html import format_html
from .models import Nota, AudioNota

@admin.register(Nota)
class NotaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'descricao_resumida', 'ultima_edicao_formatada', 'player_audio')
    search_fields = ('titulo', 'conteudo')
    list_filter = ('ultima_edicao',)  # Usando o campo 'ultima_edicao' que existe no modelo
    
    def descricao_resumida(self, obj):
        return obj.conteudo[:50] + "..." if obj.conteudo else "-"  # Usando 'conteudo' para descrição
    descricao_resumida.short_description = "Descrição"
    
    def ultima_edicao_formatada(self, obj):
        return obj.ultima_edicao.strftime('%d/%m/%Y %H:%M:%S')  # Formatando a data de edição
    ultima_edicao_formatada.short_description = "Última Edição"
    ultima_edicao_formatada.admin_order_field = 'ultima_edicao'
    
    def player_audio(self, obj):
        # Verificando se existe um áudio associado à nota
        audio = obj.audios.first()  # Pegando o primeiro áudio relacionado à nota
        if audio:
            return format_html(
                '<audio controls style="width:250px;height:40px;">'
                '<source src="{}" type="audio/mpeg">'
                'Seu navegador não suporta áudio.'
                '</audio>',
                audio.arquivo.url  # Usando o campo 'arquivo' do modelo AudioNota
            )
        return "-"
    player_audio.short_description = "Áudio"
