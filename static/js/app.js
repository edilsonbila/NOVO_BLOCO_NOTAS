// Controle de leitura de texto
const ttsController = {
    currentSpeech: null,
    
    lerTexto: function(texto) {
        this.pararLeitura();
        
        if ('speechSynthesis' in window) {
            this.currentSpeech = new SpeechSynthesisUtterance(texto);
            this.currentSpeech.lang = 'pt-BR';
            this.currentSpeech.rate = 0.9;
            
            // Seleciona voz em português
            const voices = window.speechSynthesis.getVoices();
            const portugueseVoice = voices.find(v => v.lang.includes('pt'));
            if (portugueseVoice) {
                this.currentSpeech.voice = portugueseVoice;
            }
            
            window.speechSynthesis.speak(this.currentSpeech);
        } else {
            alert('Seu navegador não suporta leitura de texto');
        }
    },
    
    pararLeitura: function() {
        if (this.currentSpeech) {
            window.speechSynthesis.cancel();
        }
    }
};

// Carrega vozes quando disponíveis
window.speechSynthesis.onvoiceschanged = function() {
    console.log('Vozes carregadas');
};

// Função para ler uma nota específica
function lerNota(noteId) {
    const noteCard = document.querySelector(`.note-card[data-id="${noteId}"]`);
    const titulo = noteCard.querySelector('h3').textContent;
    const conteudo = noteCard.querySelector('.note-content').textContent;
    
    ttsController.lerTexto(`${titulo}. ${conteudo}`);
}

// Inicialização
document.addEventListener('DOMContentLoaded', function() {
    // Tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
});