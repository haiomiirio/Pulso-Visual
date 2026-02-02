"""
Pulso Visual - Sistema de Exibição de Imagens em Milissegundos
================================================================

Aplicativo para exibição de imagens em intervalos extremamente curtos,
ideal para testes de atenção, processamento cognitivo e estímulos visuais.

Autor: Sistema Pulso Visual
Data: 2026
"""

import sys
from pathlib import Path

# Importação condicional para facilitar instalação gradual
try:
    from interface.config_window import ConfigWindow
    from PyQt5.QtWidgets import QApplication
    HAS_PYQT = True
except ImportError:
    HAS_PYQT = False
    print("PyQt5 não instalado. Execute: pip install PyQt5")

try:
    import pygame
    HAS_PYGAME = True
except ImportError:
    HAS_PYGAME = False
    print("Pygame não instalado. Execute: pip install pygame")


def main():
    """
    Função principal que inicializa o aplicativo.
    
    Fluxo:
    1. Inicializa a interface de configuração (PyQt5)
    2. Usuário configura parâmetros
    3. Lança o visualizador de imagens (Pygame)
    """
    
    if not HAS_PYQT:
        print("\n⚠️  ERRO: PyQt5 é necessário para a interface de configuração")
        print("Instale com: pip install PyQt5")
        sys.exit(1)
    
    if not HAS_PYGAME:
        print("\n⚠️  ERRO: Pygame é necessário para exibição de imagens")
        print("Instale com: pip install pygame")
        sys.exit(1)
    
    # Inicializa a aplicação PyQt
    app = QApplication(sys.argv)
    
    # Cria e exibe a janela de configuração
    config_window = ConfigWindow()
    config_window.show()
    
    # Executa o loop de eventos
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
