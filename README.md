# Pulso Visual 🧠

**Sistema Profissional de Exibição de Imagens em Milissegundos**

Aplicativo para PC desenvolvido em Python para exibição de imagens em intervalos extremamente curtos, ideal para:
- 🎯 Testes de atenção visual
- 🧠 Estudos de processamento cognitivo  
- ⚡ Treinamento de percepção rápida
- 🔬 Experimentos de psicologia experimental

---

## 🚀 Características

### Funcionalidades
- ✅ Seleção de imagens individual ou por pasta completa
- ⏱️ Controle preciso de tempo em **milissegundos**
- 🖥️ Exibição em **tela cheia** sem distrações
- 🎨 Interface gráfica intuitiva para configuração
- ⚡ Alta performance com pré-carregamento de imagens
- 🎮 Controles durante exibição (ESC para sair)

### Especificações Técnicas
- **Precisão temporal**: ~1ms (Windows) usando Pygame
- **Formatos suportados**: PNG, JPG, JPEG, BMP, GIF
- **Modo de exibição**: Tela cheia nativa com aceleração por hardware
- **Arquitetura**: Modular e escalável

---

## 📋 Requisitos

- **Python**: 3.8 ou superior
- **Sistema Operacional**: Windows, Linux ou macOS
- **Bibliotecas**: PyQt5, Pygame, Pillow

---

## 🛠️ Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/Pulso-Visual.git
cd Pulso-Visual
```

### 2. Crie um ambiente virtual (recomendado)
```bash
python -m venv venv
```

#### Ative o ambiente:
**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

---

## 🎮 Como Usar

### Execução Simples
```bash
python main.py
```

### Passo a Passo

1. **Execute o aplicativo** com `python main.py`

2. **Configure na interface:**
   - 📁 Adicione imagens individualmente ou selecione uma pasta
   - ⏱️ Defina o **tempo de exibição** (ex: 100ms)
   - ⏸️ Defina o **intervalo entre imagens** (ex: 500ms)

3. **Inicie a exibição:**
   - Clique em "▶️ Iniciar Exibição"
   - Pressione **ESPAÇO** para começar
   - Pressione **ESC** para sair a qualquer momento

---

## 📂 Estrutura do Projeto

```
Pulso-Visual/
│
├── main.py                      # Ponto de entrada do aplicativo
│
├── interface/                   # Módulo de interface gráfica
│   ├── __init__.py
│   └── config_window.py        # Janela de configuração (PyQt5)
│
├── viewer/                      # Módulo de exibição
│   ├── __init__.py
│   └── image_viewer.py         # Motor de exibição (Pygame)
│
├── requirements.txt             # Dependências
└── README.md                    # Este arquivo
```

---

## 🎯 Casos de Uso

### Exemplo 1: Teste Rápido de Percepção
- **Tempo de exibição**: 50ms
- **Intervalo**: 200ms
- **Objetivo**: Avaliar percepção visual rápida

### Exemplo 2: Estudo de Atenção Sustentada
- **Tempo de exibição**: 200ms
- **Intervalo**: 1000ms
- **Objetivo**: Medir capacidade de manter atenção

### Exemplo 3: Treinamento de Memória Visual
- **Tempo de exibição**: 100ms
- **Intervalo**: 500ms
- **Objetivo**: Fortalecer memória de curto prazo

---

## 🔧 Decisões Técnicas

### Por que PyQt5?
- ✅ Interface nativa e profissional
- ✅ Diálogos de sistema para seleção de arquivos
- ✅ Validação de entrada em tempo real
- ✅ Cross-platform

### Por que Pygame?
- ✅ **Controle de tempo preciso**: `pygame.time.wait()` oferece precisão de ~1ms
- ✅ **Performance superior**: Acesso direto ao buffer de vídeo
- ✅ **Aceleração por hardware**: SDL2 com suporte a GPU
- ✅ **Tela cheia nativa**: Sem bordas ou distrações
- ✅ **Leve**: Menor overhead que frameworks pesados

### Otimizações Implementadas
1. **Pré-carregamento**: Todas as imagens são carregadas na memória antes da exibição
2. **Pré-processamento**: Imagens são redimensionadas uma única vez
3. **Conversão de formato**: Otimização para o formato nativo do display
4. **Sem I/O durante exibição**: Eliminação de latência de disco
5. **Hardware Surface**: Uso de superfície de hardware para rendering mais rápido

---

## 📊 Precisão Temporal

| Plataforma | Precisão Típica | Observações |
|------------|----------------|-------------|
| Windows | ~1-2ms | Excelente para a maioria dos casos |
| Linux | ~1ms | Melhor precisão com kernel RT |
| macOS | ~2-3ms | Boa para uso geral |

**Nota**: A precisão pode variar dependendo da carga do sistema e do hardware.

---

## 🔮 Melhorias Futuras

### Curto Prazo
- [ ] Randomização da ordem de exibição
- [ ] Logs detalhados de sessão (timestamps)
- [ ] Suporte a vídeos curtos
- [ ] Modo de repetição em loop
- [ ] Estatísticas pós-exibição

### Médio Prazo
- [ ] Respostas do usuário (teclas durante exibição)
- [ ] Exportação de dados para análise
- [ ] Perfis de configuração salvos
- [ ] Suporte a múltiplos monitores
- [ ] API REST para controle remoto

### Longo Prazo (Versão Mobile)
- [ ] **Android**: Usando Kivy ou BeeWare
- [ ] **iOS**: Usando BeeWare
- [ ] Sincronização entre dispositivos
- [ ] Modo colaborativo (múltiplos participantes)

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/MinhaFeature`)
3. Commit suas mudanças (`git commit -m 'Adiciona MinhaFeature'`)
4. Push para a branch (`git push origin feature/MinhaFeature`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

---

## 👨‍💻 Autor

Desenvolvido com 💙 para pesquisadores, educadores e entusiastas da cognição.

---

## 📞 Suporte

Encontrou um bug? Tem uma sugestão? 

- 🐛 Abra uma [issue](https://github.com/seu-usuario/Pulso-Visual/issues)
- 💡 Compartilhe suas ideias nas discussões

---

## 🙏 Agradecimentos

- Comunidade Pygame pela excelente biblioteca
- Comunidade PyQt pela robustez do framework
- Pesquisadores que inspiraram este projeto

---

**Pulso Visual** - Onde milissegundos fazem a diferença! ⚡🧠