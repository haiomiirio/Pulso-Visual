"""
Visualizador Overlay - Pulso Visual
====================================

Exibe imagens em overlay transparente sobre tudo que está na tela.
Permite continuar usando o computador enquanto mensagens subliminares aparecem.

Mudança de Arquitetura:
- PyQt5 em vez de Pygame (suporte a transparência)
- Janela sempre por cima (WindowStaysOnTopHint)
- Sem bordas e transparente
- QTimer para controle preciso de tempo
"""

from PyQt5.QtWidgets import QWidget, QLabel, QApplication
from PyQt5.QtCore import Qt, QTimer, QRect
from PyQt5.QtGui import QPixmap, QPainter, QColor
from typing import List
from pathlib import Path
import sys


class OverlayViewer(QWidget):
    """
    Janela transparente que exibe imagens em overlay.
    
    Características:
    - Sempre no topo (acima de todas as janelas)
    - Sem bordas ou decorações
    - Fundo transparente
    - Não bloqueia interação com outras janelas
    """
    
    def __init__(self, image_paths: List[str], display_time_ms: int, interval_time_ms: int, loop_enabled: bool = False):
        super().__init__()
        
        self.image_paths = image_paths
        self.display_time_ms = display_time_ms
        self.interval_time_ms = interval_time_ms
        self.loop_enabled = loop_enabled
        
        self.current_index = 0
        self.loop_count = 0
        self.is_showing_image = False
        
        # Carrega imagens
        self.images = []
        self.load_images()
        
        # Configura a janela
        self.init_ui()
        
        # Timers
        self.display_timer = QTimer()
        self.display_timer.setSingleShot(True)
        self.display_timer.timeout.connect(self.hide_image)
        
        self.interval_timer = QTimer()
        self.interval_timer.setSingleShot(True)
        self.interval_timer.timeout.connect(self.show_next_image)
        
        print("\n✅ Visualizador iniciado em segundo plano!")
        print("📌 As imagens aparecerão sobre tudo na tela")
        print("🖥️ Continue usando o computador normalmente")
        print("⏹️ Pressione Ctrl+C no terminal para parar\n")
    
    def init_ui(self):
        """Configura a janela overlay."""
        
        # Obtém tamanho da tela
        screen = QApplication.primaryScreen().geometry()
        self.screen_width = screen.width()
        self.screen_height = screen.height()
        
        # Configura janela para ocupar tela inteira (mas transparente)
        self.setGeometry(0, 0, self.screen_width, self.screen_height)
        
        # Flags importantes para overlay
        self.setWindowFlags(
            Qt.WindowStaysOnTopHint |      # Sempre no topo
            Qt.FramelessWindowHint |        # Sem bordas
            Qt.Tool |                       # Não aparece na barra de tarefas
            Qt.WindowTransparentForInput    # Permite cliques passarem através
        )
        
        # Fundo completamente transparente
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        
        # Label para exibir imagens
        self.image_label = QLabel(self)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setGeometry(0, 0, self.screen_width, self.screen_height)
        
        # Inicialmente invisível
        self.image_label.hide()
        
        self.show()
    
    def load_images(self):
        """Carrega todas as imagens."""
        print(f"\n🔄 Carregando {len(self.image_paths)} imagens...")
        
        for idx, image_path in enumerate(self.image_paths, 1):
            try:
                pixmap = QPixmap(image_path)
                if not pixmap.isNull():
                    self.images.append(pixmap)
                    if idx % 10 == 0 or idx == len(self.image_paths):
                        print(f"   ✅ {idx}/{len(self.image_paths)} imagens carregadas")
                else:
                    print(f"   ⚠️ Falha ao carregar: {Path(image_path).name}")
            except Exception as e:
                print(f"   ⚠️ Erro: {Path(image_path).name} - {e}")
        
        print(f"✅ {len(self.images)} imagens prontas\n")
    
    def start(self):
        """Inicia a exibição."""
        if not self.images:
            print("❌ Nenhuma imagem válida para exibir")
            QApplication.quit()
            return
        
        if self.loop_enabled:
            print("▶️ Iniciando em LOOP INFINITO...")
        else:
            print("▶️ Iniciando exibição única...")
        
        self.show_next_image()
    
    def show_next_image(self):
        """Exibe a próxima imagem."""
        
        # Verifica se acabou o ciclo
        if self.current_index >= len(self.images):
            if self.loop_enabled:
                self.loop_count += 1
                self.current_index = 0
                print(f"\n🔄 Ciclo {self.loop_count} iniciado")
            else:
                print("\n✅ Exibição concluída!")
                QApplication.quit()
                return
        
        # Pega a imagem atual
        pixmap = self.images[self.current_index]
        
        # Redimensiona mantendo proporção (máximo 80% da tela)
        max_width = int(self.screen_width * 0.8)
        max_height = int(self.screen_height * 0.8)
        
        scaled_pixmap = pixmap.scaled(
            max_width, max_height,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        
        # Centraliza a imagem
        x = (self.screen_width - scaled_pixmap.width()) // 2
        y = (self.screen_height - scaled_pixmap.height()) // 2
        
        self.image_label.setGeometry(x, y, scaled_pixmap.width(), scaled_pixmap.height())
        self.image_label.setPixmap(scaled_pixmap)
        self.image_label.show()
        
        self.is_showing_image = True
        
        # Log apenas no primeiro ciclo ou se não for loop
        if self.loop_count == 0 or not self.loop_enabled:
            print(f"   🖼️ Imagem {self.current_index + 1}/{len(self.images)} - {self.display_time_ms}ms")
        
        self.current_index += 1
        
        # Agenda para esconder a imagem
        self.display_timer.start(self.display_time_ms)
    
    def hide_image(self):
        """Esconde a imagem atual."""
        self.image_label.hide()
        self.is_showing_image = False
        
        # Agenda próxima imagem após o intervalo
        if self.interval_time_ms > 0:
            self.interval_timer.start(self.interval_time_ms)
        else:
            self.show_next_image()
    
    def stop(self):
        """Para a exibição."""
        self.display_timer.stop()
        self.interval_timer.stop()
        self.image_label.hide()
        self.hide()
        print("\n⏹️ Exibição parada")
        if self.loop_enabled and self.loop_count > 0:
            print(f"   Ciclos completados: {self.loop_count}")
    
    def keyPressEvent(self, event):
        """Captura tecla ESC para sair."""
        if event.key() == Qt.Key_Escape:
            print("\n⏹️ Exibição interrompida")
            if self.loop_enabled:
                print(f"   Ciclos completados: {self.loop_count}")
            QApplication.quit()


def run_overlay_viewer(image_paths: List[str], display_time_ms: int, interval_time_ms: int, loop_enabled: bool = False):
    """
    Função auxiliar para iniciar o visualizador overlay.
    
    Args:
        image_paths: Lista de caminhos das imagens
        display_time_ms: Tempo de exibição em milissegundos
        interval_time_ms: Intervalo entre imagens em milissegundos
        loop_enabled: Se True, repete infinitamente
    """
    # Usa a instância existente do QApplication
    app = QApplication.instance()
    
    viewer = OverlayViewer(image_paths, display_time_ms, interval_time_ms, loop_enabled)
    viewer.start()
    
    # Não chama exec_() novamente - já está rodando
