"""
Módulo principal do backend: inicialização dos serviços de captura de áudio.
"""

from backend.audio.mic_capture import MicCapture
from backend.audio.sys_capture import SystemCapture


def main():
    # Inicializa captura do microfone
    mic = MicCapture()
    mic.start()

    # Inicializa captura do sistema (loopback)
    sys_audio = SystemCapture()
    sys_audio.start()

    print("Captura de áudio iniciada. Pressione Ctrl+C para sair.")
    try:
        while True:
            pass  # Loop principal
    except KeyboardInterrupt:
        print("Encerrando...")
        mic.stop()
        sys_audio.stop()

if __name__ == "__main__":
    main()
