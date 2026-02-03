"""
Interface de Configuração - Pulso Visual
=========================================

Janela PyQt5 para configuração dos parâmetros de exibição.

Escolha técnica:
- PyQt5 oferece widgets nativos e interface profissional
- Facilita seleção de arquivos/pastas com diálogos do sistema
- Validação de entrada em tempo real
"""

from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QSpinBox, QListWidget, QFileDialog, QGroupBox, QMessageBox,
    QListWidgetItem, QCheckBox
)
from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QFont, QPixmap, QIcon
from pathlib import Path
from typing import List
import os


class ConfigWindow(QMainWindow):
    """
    Janela principal de configuração do aplicativo.
    
    Permite ao usuário:
    - Selecionar imagens individualmente ou por pasta
    - Configurar tempo de exibição (ms)
    - Configurar intervalo entre imagens (ms)
    - Iniciar a exibição
    """
    
    def __init__(self):
        super().__init__()
        self.image_paths: List[str] = []
        self.viewer = None  # Armazena o viewer ativo
        self.init_ui()
    
    def init_ui(self):
        """Inicializa todos os componentes da interface."""
        
        self.setWindowTitle("Pulso Visual - Configuração")
        self.setGeometry(100, 100, 800, 600)
        
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Título
        title = QLabel("Pulso Visual")
        title_font = QFont()
        title_font.setPointSize(20)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)
        
        subtitle = QLabel("Mensagens Subliminares em Overlay - Use enquanto trabalha!")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #666; margin-bottom: 20px;")
        main_layout.addWidget(subtitle)
        
        # Seção de seleção de imagens
        self._create_image_selection_section(main_layout)
        
        # Seção de configuração de tempo
        self._create_timing_section(main_layout)
        
        # Botão de iniciar
        self._create_start_button(main_layout)
        
        # Aplicar estilo
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #cccccc;
                border-radius: 6px;
                margin-top: 12px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:disabled {
                background-color: #cccccc;
            }
            #startButton {
                background-color: #2196F3;
                font-size: 16px;
                padding: 15px;
            }
            #startButton:hover {
                background-color: #0b7dda;
            }
        """)
    
    def _create_image_selection_section(self, parent_layout):
        """
        Cria a seção de seleção de imagens.
        
        Permite adicionar imagens individualmente ou carregar uma pasta inteira.
        """
        group = QGroupBox("1. Seleção de Imagens")
        layout = QVBoxLayout()
        
        # Botões de seleção
        button_layout = QHBoxLayout()
        
        btn_add_images = QPushButton("➕ Adicionar Imagens")
        btn_add_images.clicked.connect(self.add_images)
        button_layout.addWidget(btn_add_images)
        
        btn_add_folder = QPushButton("📁 Adicionar Pasta")
        btn_add_folder.clicked.connect(self.add_folder)
        button_layout.addWidget(btn_add_folder)
        
        btn_clear = QPushButton("🗑️ Limpar Lista")
        btn_clear.clicked.connect(self.clear_images)
        btn_clear.setStyleSheet("background-color: #f44336;")
        button_layout.addWidget(btn_clear)
        
        btn_remove = QPushButton("❌ Remover Selecionada")
        btn_remove.clicked.connect(self.remove_selected_image)
        btn_remove.setStyleSheet("background-color: #FF9800;")
        button_layout.addWidget(btn_remove)
        
        layout.addLayout(button_layout)
        
        # Lista de imagens com miniaturas
        self.image_list = QListWidget()
        self.image_list.setMinimumHeight(250)
        self.image_list.setIconSize(QSize(64, 64))  # Tamanho das miniaturas
        self.image_list.setViewMode(QListWidget.ListMode)
        self.image_list.setResizeMode(QListWidget.Adjust)
        layout.addWidget(self.image_list)
        
        # Contador de imagens
        self.image_count_label = QLabel("Nenhuma imagem selecionada")
        self.image_count_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.image_count_label)
        
        group.setLayout(layout)
        parent_layout.addWidget(group)
    
    def _create_timing_section(self, parent_layout):
        """
        Cria a seção de configuração de tempo.
        
        Controles de precisão de milissegundos para:
        - Tempo de exibição de cada imagem
        - Intervalo entre imagens
        """
        group = QGroupBox("2. Configuração de Tempo (Milissegundos)")
        layout = QVBoxLayout()
        
        # Tempo de exibição
        display_layout = QHBoxLayout()
        display_layout.addWidget(QLabel("⏱️ Tempo de Exibição (ms):"))
        
        self.display_time_spin = QSpinBox()
        self.display_time_spin.setMinimum(1)
        self.display_time_spin.setMaximum(60000)  # 60 segundos máximo
        self.display_time_spin.setValue(20)  # Padrão: 20ms (subliminar)
        self.display_time_spin.setSuffix(" ms")
        self.display_time_spin.setMinimumWidth(150)
        display_layout.addWidget(self.display_time_spin)
        display_layout.addStretch()
        
        layout.addLayout(display_layout)
        
        # Intervalo entre imagens
        interval_layout = QHBoxLayout()
        interval_layout.addWidget(QLabel("⏸️ Intervalo entre Imagens (ms):"))
        
        self.interval_time_spin = QSpinBox()
        self.interval_time_spin.setMinimum(0)
        self.interval_time_spin.setMaximum(60000)
        self.interval_time_spin.setValue(50)  # Padrão: 50ms (rápido)
        self.interval_time_spin.setSuffix(" ms")
        self.interval_time_spin.setMinimumWidth(150)
        interval_layout.addWidget(self.interval_time_spin)
        interval_layout.addStretch()
        
        layout.addLayout(interval_layout)
        
        # Informações
        info_label = QLabel(
            "💡 Mensagens Subliminares: 10-30ms (imperceptível)\n"
            "⚡ Percepção Rápida: 50-100ms | 🧠 Estudo: 200-500ms"
        )
        info_label.setStyleSheet("color: #666; font-size: 11px; margin-top: 10px;")
        info_label.setWordWrap(True)
        layout.addWidget(info_label)
        
        group.setLayout(layout)
        parent_layout.addWidget(group)
    
    def _create_start_button(self, parent_layout):
        """Cria os botões de iniciar a exibição."""
        
        # Container para os botões
        button_container = QHBoxLayout()
        
        # Botão de exibição normal (uma vez)
        self.start_button = QPushButton("▶️ Iniciar Exibição (1x)")
        self.start_button.setObjectName("startButton")
        self.start_button.clicked.connect(lambda: self.start_display(loop=False))
        self.start_button.setEnabled(False)
        button_container.addWidget(self.start_button)
        
        # Botão de exibição em loop
        self.loop_button = QPushButton("🔄 Iniciar em Loop Infinito")
        self.loop_button.setObjectName("loopButton")
        self.loop_button.clicked.connect(lambda: self.start_display(loop=True))
        self.loop_button.setEnabled(False)
        self.loop_button.setStyleSheet("""
            #loopButton {
                background-color: #9C27B0;
                color: white;
                border: none;
                padding: 15px;
                border-radius: 4px;
                font-weight: bold;
                font-size: 16px;
            }
            #loopButton:hover {
                background-color: #7B1FA2;
            }
            #loopButton:disabled {
                background-color: #cccccc;
            }
        """)
        button_container.addWidget(self.loop_button)
        
        parent_layout.addLayout(button_container)
        
        # Botão de parar
        self.stop_button = QPushButton("⏹️ Parar Exibição")
        self.stop_button.setObjectName("stopButton")
        self.stop_button.clicked.connect(self.stop_display)
        self.stop_button.setEnabled(False)
        self.stop_button.setStyleSheet("""
            #stopButton {
                background-color: #f44336;
                color: white;
                border: none;
                padding: 12px;
                border-radius: 4px;
                font-weight: bold;
                font-size: 14px;
            }
            #stopButton:hover {
                background-color: #d32f2f;
            }
            #stopButton:disabled {
                background-color: #cccccc;
            }
        """)
        parent_layout.addWidget(self.stop_button)
    
    def add_images(self):
        """
        Adiciona imagens individuais à lista.
        
        Formatos suportados: PNG, JPG, JPEG, BMP, GIF
        """
        file_dialog = QFileDialog()
        files, _ = file_dialog.getOpenFileNames(
            self,
            "Selecionar Imagens",
            "",
            "Imagens (*.png *.jpg *.jpeg *.bmp *.gif);;Todos os Arquivos (*.*)"
        )
        
        if files:
            for file_path in files:
                if file_path not in self.image_paths:
                    self.image_paths.append(file_path)
                    self._add_image_to_list(file_path)
            
            self.update_image_count()
    
    def add_folder(self):
        """
        Adiciona todas as imagens de uma pasta.
        
        Busca recursivamente por arquivos de imagem.
        """
        folder_path = QFileDialog.getExistingDirectory(
            self,
            "Selecionar Pasta com Imagens"
        )
        
        if folder_path:
            # Extensões suportadas
            image_extensions = {'.png', '.jpg', '.jpeg', '.bmp', '.gif'}
            
            # Buscar imagens na pasta
            folder = Path(folder_path)
            added_count = 0
            
            for file_path in folder.rglob('*'):
                if file_path.suffix.lower() in image_extensions:
                    file_str = str(file_path)
                    if file_str not in self.image_paths:
                        self.image_paths.append(file_str)
                        self._add_image_to_list(file_str)
                        added_count += 1
            
            if added_count > 0:
                QMessageBox.information(
                    self,
                    "Imagens Adicionadas",
                    f"{added_count} imagem(ns) adicionada(s) da pasta."
                )
            else:
                QMessageBox.warning(
                    self,
                    "Nenhuma Imagem Encontrada",
                    "Não foram encontradas imagens válidas na pasta selecionada."
                )
            
            self.update_image_count()
    
    def clear_images(self):
        """Limpa a lista de imagens."""
        self.image_paths.clear()
        self.image_list.clear()
        self.update_image_count()
    
    def _add_image_to_list(self, file_path: str):
        """Adiciona imagem à lista com miniatura."""
        try:
            # Cria item com miniatura
            item = QListWidgetItem()
            
            # Carrega e redimensiona a imagem para miniatura
            pixmap = QPixmap(file_path)
            if not pixmap.isNull():
                thumbnail = pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                item.setIcon(QIcon(thumbnail))
            
            # Define o texto (nome do arquivo)
            item.setText(Path(file_path).name)
            item.setToolTip(file_path)  # Caminho completo no tooltip
            
            self.image_list.addItem(item)
        except Exception as e:
            # Se falhar, adiciona sem miniatura
            self.image_list.addItem(Path(file_path).name)
    
    def remove_selected_image(self):
        """Remove a imagem selecionada da lista."""
        current_row = self.image_list.currentRow()
        
        if current_row >= 0:
            # Remove da lista visual
            self.image_list.takeItem(current_row)
            
            # Remove do array de paths
            del self.image_paths[current_row]
            
            self.update_image_count()
        else:
            QMessageBox.warning(
                self,
                "Nenhuma Seleção",
                "Por favor, selecione uma imagem da lista para remover."
            )
    
    def update_image_count(self):
        """Atualiza o contador de imagens e habilita/desabilita os botões iniciar."""
        count = len(self.image_paths)
        
        if count == 0:
            self.image_count_label.setText("Nenhuma imagem selecionada")
            self.start_button.setEnabled(False)
            self.loop_button.setEnabled(False)
        else:
            self.image_count_label.setText(f"✅ {count} imagem(ns) selecionada(s)")
            self.start_button.setEnabled(True)
            self.loop_button.setEnabled(True)
    
    def start_display(self, loop: bool = False):
        """
        Inicia a exibição das imagens.
        
        Args:
            loop: Se True, repete as imagens infinitamente
        
        Fecha a janela de configuração e lança o visualizador Pygame.
        """
        if not self.image_paths:
            QMessageBox.warning(
                self,
                "Nenhuma Imagem",
                "Por favor, selecione pelo menos uma imagem antes de iniciar."
            )
            return
        
        # Obter configurações
        display_time = self.display_time_spin.value()
        interval_time = self.interval_time_spin.value()
        
        # Para o viewer anterior se existir
        if self.viewer is not None:
            self.viewer.stop()
            self.viewer.deleteLater()
            self.viewer = None
        
        # Importar e iniciar o visualizador OVERLAY
        from viewer.overlay_viewer import OverlayViewer
        
        self.viewer = OverlayViewer(
            image_paths=self.image_paths,
            display_time_ms=display_time,
            interval_time_ms=interval_time,
            loop_enabled=loop
        )
        self.viewer.start()
        
        # Atualiza botões
        self.stop_button.setEnabled(True)
    
    def stop_display(self):
        """Para a exibição atual."""
        if self.viewer is not None:
            self.viewer.stop()
            self.viewer.deleteLater()
            self.viewer = None
        
        self.stop_button.setEnabled(False)
