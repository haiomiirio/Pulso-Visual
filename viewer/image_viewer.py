"""
Visualizador de Imagens - Pulso Visual
=======================================

Motor de exibição de imagens usando Pygame.

Escolha técnica - Por que Pygame?
----------------------------------
1. **Controle de Tempo Preciso**: pygame.time.Clock() oferece controle em milissegundos
2. **Renderização Rápida**: Acesso direto ao buffer de vídeo, menor latência
3. **Tela Cheia Nativa**: Suporte completo a fullscreen sem bordas
4. **Performance**: Mais leve que PyQt para rendering contínuo
5. **Hardware Acceleration**: Usa SDL2 por baixo (aceleração por GPU quando disponível)

Lógica de Funcionamento:
-------------------------
1. Inicializa Pygame em modo tela cheia
2. Pré-carrega todas as imagens na memória (evita I/O durante exibição)
3. Redimensiona imagens para caber na tela mantendo proporção
4. Loop de exibição:
   - Exibe imagem por X ms (display_time)
   - Exibe tela preta por Y ms (interval_time)
   - Usa pygame.time.wait() para precisão de milissegundos
5. Permite sair com ESC a qualquer momento

Precisão Temporal:
------------------
- pygame.time.wait(): Precisão de ~1ms em Windows
- pygame.time.Clock(): Controle de framerate
- Sem garbage collection durante exibição (tudo pré-carregado)
"""

import pygame
import sys
from pathlib import Path
from typing import List, Tuple


class ImageViewer:
    """
    Visualizador de imagens em tela cheia com controle preciso de tempo.
    
    Attributes:
        image_paths: Lista de caminhos para as imagens
        display_time_ms: Tempo de exibição de cada imagem (ms)
        interval_time_ms: Intervalo entre imagens (ms)
        screen: Surface do Pygame (tela)
        clock: Relógio do Pygame para controle de tempo
        images: Lista de imagens pré-carregadas e redimensionadas
    """
    
    def __init__(self, image_paths: List[str], display_time_ms: int, interval_time_ms: int, loop_enabled: bool = False):
        """
        Inicializa o visualizador.
        
        Args:
            image_paths: Caminhos das imagens a serem exibidas
            display_time_ms: Tempo de exibição por imagem (milissegundos)
            interval_time_ms: Intervalo entre imagens (milissegundos)
            loop_enabled: Se True, repete as imagens infinitamente
        """
        self.image_paths = image_paths
        self.display_time_ms = display_time_ms
        self.interval_time_ms = interval_time_ms
        self.loop_enabled = loop_enabled
        
        self.screen = None
        self.clock = None
        self.images = []
        self.screen_size = None
        
    def init_pygame(self):
        """
        Inicializa o Pygame e configura a tela cheia.
        
        Configurações:
        - FULLSCREEN: Tela cheia sem bordas
        - HWSURFACE: Hardware surface (mais rápido)
        - DOUBLEBUF: Double buffering (previne flickering)
        """
        pygame.init()
        
        # Obtém informações do monitor
        display_info = pygame.display.Info()
        self.screen_size = (display_info.current_w, display_info.current_h)
        
        # Cria tela em fullscreen
        self.screen = pygame.display.set_mode(
            self.screen_size,
            pygame.FULLSCREEN | pygame.HWSURFACE | pygame.DOUBLEBUF
        )
        
        pygame.display.set_caption("Pulso Visual")
        
        # Esconde o cursor do mouse
        pygame.mouse.set_visible(False)
        
        # Inicializa o relógio
        self.clock = pygame.time.Clock()
    
    def load_and_prepare_images(self):
        """
        Carrega todas as imagens na memória e as redimensiona.
        
        Otimizações:
        - Carregamento prévio evita I/O durante exibição
        - Redimensionamento prévio evita processamento durante exibição
        - Converte para formato nativo do display (mais rápido para blit)
        - Mantém proporção original das imagens
        """
        print(f"\n🔄 Carregando {len(self.image_paths)} imagens...")
        
        for idx, image_path in enumerate(self.image_paths, 1):
            try:
                # Carrega a imagem
                original_image = pygame.image.load(image_path)
                
                # Redimensiona mantendo proporção
                resized_image = self._resize_image_to_fit(original_image, self.screen_size)
                
                # Converte para formato nativo (aceleração)
                optimized_image = resized_image.convert()
                
                self.images.append(optimized_image)
                
                # Feedback de progresso
                if idx % 10 == 0 or idx == len(self.image_paths):
                    print(f"   ✅ {idx}/{len(self.image_paths)} imagens carregadas")
                
            except Exception as e:
                print(f"   ⚠️  Erro ao carregar {Path(image_path).name}: {e}")
        
        print(f"✅ {len(self.images)} imagens prontas para exibição\n")
    
    def _resize_image_to_fit(self, image: pygame.Surface, target_size: Tuple[int, int]) -> pygame.Surface:
        """
        Redimensiona uma imagem para caber na tela mantendo a proporção.
        
        Args:
            image: Imagem original
            target_size: Tamanho alvo (largura, altura)
        
        Returns:
            Imagem redimensionada
        """
        img_width, img_height = image.get_size()
        target_width, target_height = target_size
        
        # Calcula a proporção
        width_ratio = target_width / img_width
        height_ratio = target_height / img_height
        
        # Usa a menor proporção para garantir que a imagem caiba
        scale = min(width_ratio, height_ratio)
        
        # Novos dimensões
        new_width = int(img_width * scale)
        new_height = int(img_height * scale)
        
        # Redimensiona suavemente
        return pygame.transform.smoothscale(image, (new_width, new_height))
    
    def _center_image_on_screen(self, image: pygame.Surface) -> Tuple[int, int]:
        """
        Calcula a posição para centralizar a imagem na tela.
        
        Args:
            image: Imagem a ser centralizada
        
        Returns:
            Tupla (x, y) com a posição top-left para centralizar
        """
        img_width, img_height = image.get_size()
        screen_width, screen_height = self.screen_size
        
        x = (screen_width - img_width) // 2
        y = (screen_height - img_height) // 2
        
        return (x, y)
    
    def display_image(self, image: pygame.Surface):
        """
        Exibe uma imagem centralizada na tela.
        
        Args:
            image: Imagem a ser exibida
        """
        # Preenche o fundo com preto
        self.screen.fill((0, 0, 0))
        
        # Centraliza e desenha a imagem
        position = self._center_image_on_screen(image)
        self.screen.blit(image, position)
        
        # Atualiza a tela
        pygame.display.flip()
    
    def display_blank_screen(self):
        """Exibe uma tela preta (intervalo entre imagens)."""
        self.screen.fill((0, 0, 0))
        pygame.display.flip()
    
    def check_for_exit(self) -> bool:
        """
        Verifica se o usuário quer sair.
        
        Returns:
            True se deve sair, False caso contrário
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return True
        return False
    
    def run(self):
        """
        Executa o loop principal de exibição.
        
        Fluxo:
        1. Inicializa Pygame
        2. Carrega imagens
        3. Exibe instruções iniciais
        4. Loop de exibição:
           - Para cada imagem:
             * Exibe por display_time_ms
             * Intervalo por interval_time_ms
        5. Finaliza
        """
        try:
            # Inicialização
            self.init_pygame()
            self.load_and_prepare_images()
            
            if not self.images:
                print("❌ Nenhuma imagem foi carregada com sucesso.")
                self.cleanup()
                return
            
            # Tela de instruções
            self._show_start_screen()
            
            # Loop principal de exibição
            loop_count = 0
            
            if self.loop_enabled:
                print("▶️  Iniciando exibição em LOOP INFINITO...")
                print("   Pressione ESC para sair\n")
            else:
                print("▶️  Iniciando exibição...\n")
            
            while True:
                loop_count += 1
                
                if self.loop_enabled and loop_count > 1:
                    print(f"\n🔄 Ciclo {loop_count}...\n")
                
                for idx, image in enumerate(self.images, 1):
                    # Verifica se usuário quer sair
                    if self.check_for_exit():
                        print("\n⏹️  Exibição interrompida pelo usuário")
                        if self.loop_enabled:
                            print(f"   Total de ciclos completados: {loop_count - 1}")
                        self._show_end_screen()
                        return
                    
                    # Exibe a imagem
                    self.display_image(image)
                    if loop_count == 1 or not self.loop_enabled:
                        print(f"   🖼️  Imagem {idx}/{len(self.images)} - {self.display_time_ms}ms")
                    
                    # Aguarda o tempo de exibição
                    pygame.time.wait(self.display_time_ms)
                    
                    # Verifica novamente antes do intervalo
                    if self.check_for_exit():
                        print("\n⏹️  Exibição interrompida pelo usuário")
                        if self.loop_enabled:
                            print(f"   Total de ciclos completados: {loop_count - 1}")
                        self._show_end_screen()
                        return
                    
                    # Intervalo (tela preta)
                    if self.interval_time_ms > 0:
                        self.display_blank_screen()
                        pygame.time.wait(self.interval_time_ms)
                
                # Se não está em loop, sai
                if not self.loop_enabled:
                    break
            
            # Tela final
            self._show_end_screen()
            
        except Exception as e:
            print(f"\n❌ Erro durante exibição: {e}")
            import traceback
            traceback.print_exc()
        
        finally:
            self.cleanup()
    
    def _show_start_screen(self):
        """Exibe tela de instruções antes de começar."""
        self.screen.fill((0, 0, 0))
        
        # Configuração de fonte
        font_large = pygame.font.Font(None, 72)
        font_small = pygame.font.Font(None, 36)
        
        # Texto
        title = font_large.render("Pulso Visual", True, (255, 255, 255))
        subtitle = font_small.render(f"{len(self.images)} imagens | {self.display_time_ms}ms cada", True, (200, 200, 200))
        instruction = font_small.render("Pressione ESPAÇO para começar | ESC para sair", True, (150, 150, 150))
        
        # Centraliza textos
        screen_width, screen_height = self.screen_size
        
        self.screen.blit(title, ((screen_width - title.get_width()) // 2, screen_height // 2 - 100))
        self.screen.blit(subtitle, ((screen_width - subtitle.get_width()) // 2, screen_height // 2))
        self.screen.blit(instruction, ((screen_width - instruction.get_width()) // 2, screen_height // 2 + 100))
        
        pygame.display.flip()
        
        # Aguarda o usuário pressionar ESPAÇO
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    waiting = False
                    pygame.mouse.set_visible(True)
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    waiting = False
            
            self.clock.tick(30)  # 30 FPS durante espera
    
    def _show_end_screen(self):
        """Exibe tela de finalização."""
        self.screen.fill((0, 0, 0))
        
        font_large = pygame.font.Font(None, 72)
        font_small = pygame.font.Font(None, 36)
        
        title = font_large.render("Concluído!", True, (100, 255, 100))
        instruction = font_small.render("Pressione qualquer tecla para sair", True, (150, 150, 150))
        
        screen_width, screen_height = self.screen_size
        
        self.screen.blit(title, ((screen_width - title.get_width()) // 2, screen_height // 2 - 50))
        self.screen.blit(instruction, ((screen_width - instruction.get_width()) // 2, screen_height // 2 + 50))
        
        pygame.display.flip()
        
        print("\n✅ Exibição concluída!")
        print("Pressione qualquer tecla para sair...")
        
        # Aguarda tecla
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                    waiting = False
            
            self.clock.tick(30)
    
    def cleanup(self):
        """Limpa recursos e finaliza o Pygame."""
        try:
            if pygame.get_init():
                pygame.mouse.set_visible(True)
                pygame.quit()
        except:
            pass
        print("\n👋 Até logo!")
