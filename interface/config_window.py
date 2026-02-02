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
    QLabel, QSpinBox, QListWidget, QFileDialog, QGroupBox, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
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
        
        subtitle = QLabel("Sistema de Exibição de Imagens em Milissegundos")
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
        
        layout.addLayout(button_layout)
        
        # Lista de imagens
        self.image_list = QListWidget()
        self.image_list.setMinimumHeight(200)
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
        self.display_time_spin.setValue(100)  # Padrão: 100ms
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
        self.interval_time_spin.setValue(500)  # Padrão: 500ms
        self.interval_time_spin.setSuffix(" ms")
        self.interval_time_spin.setMinimumWidth(150)
        interval_layout.addWidget(self.interval_time_spin)
        interval_layout.addStretch()
        
        layout.addLayout(interval_layout)
        
        # Informações
        info_label = QLabel(
            "💡 Dica: Para testes rápidos, use 50-200ms de exibição.\n"
            "Para estudos de atenção, experimente intervalos variados."
        )
        info_label.setStyleSheet("color: #666; font-size: 11px; margin-top: 10px;")
        info_label.setWordWrap(True)
        layout.addWidget(info_label)
        
        group.setLayout(layout)
        parent_layout.addWidget(group)
    
    def _create_start_button(self, parent_layout):
        """Cria o botão de iniciar a exibição."""
        
        self.start_button = QPushButton("▶️ Iniciar Exibição")
        self.start_button.setObjectName("startButton")
        self.start_button.clicked.connect(self.start_display)
        self.start_button.setEnabled(False)  # Desabilitado até ter imagens
        
        parent_layout.addWidget(self.start_button)
    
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
                    self.image_list.addItem(Path(file_path).name)
            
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
                        self.image_list.addItem(file_path.name)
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
    
    def update_image_count(self):
        """Atualiza o contador de imagens e habilita/desabilita o botão iniciar."""
        count = len(self.image_paths)
        
        if count == 0:
            self.image_count_label.setText("Nenhuma imagem selecionada")
            self.start_button.setEnabled(False)
        else:
            self.image_count_label.setText(f"✅ {count} imagem(ns) selecionada(s)")
            self.start_button.setEnabled(True)
    
    def start_display(self):
        """
        Inicia a exibição das imagens.
        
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
        
        # Fechar a janela de configuração
        self.close()
        
        # Importar e iniciar o visualizador
        from viewer.image_viewer import ImageViewer
        
        viewer = ImageViewer(
            image_paths=self.image_paths,
            display_time_ms=display_time,
            interval_time_ms=interval_time
        )
        viewer.run()
