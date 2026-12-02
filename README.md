# Audio Transcriber

Aplicação desktop para transcrição automática de arquivos de áudio utilizando OpenAI Whisper, com suporte a diferentes modelos de reconhecimento de voz e visualização de ondas sonoras.

## Sobre o projeto

O Audio Transcriber é uma ferramenta desenvolvida em Python que permite converter arquivos de áudio em texto por meio do modelo Whisper.

A aplicação possui uma interface gráfica intuitiva, permitindo selecionar arquivos, configurar o modelo de transcrição e escolher o idioma do conteúdo.

Além da transcrição, o sistema oferece a geração de gráficos da forma de onda do áudio, facilitando sua visualização e análise.

## Funcionalidades

- Seleção de arquivos de áudio.
- Transcrição automática utilizando OpenAI Whisper.
- Escolha entre diferentes modelos de reconhecimento:
  - Tiny
  - Base
  - Small
  - Medium
  - Large
- Seleção do idioma da transcrição.
- Visualização da forma de onda do áudio.
- Estimativa de tempo de processamento.
- Execução de tarefas em segundo plano.
- Indicador de progresso durante o processamento.
- Salvamento automático das transcrições em arquivos `.txt`.
- Organização dos resultados em diretórios separados por áudio.

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal |
| CustomTkinter | Interface gráfica |
| OpenAI Whisper | Reconhecimento e transcrição de voz |
| Librosa | Processamento e análise de áudio |
| Matplotlib | Geração de gráficos |
| Pillow | Manipulação de imagens |
| NumPy | Operações numéricas |
| SoundFile | Suporte ao processamento de áudio |

## Estrutura do projeto

```text
audio-transcriber/
├── services/
│   ├── audio_service.py
│   └── whisper_service.py
├── app.py
├── requirements.txt
└── .gitignore
```

## Pré-requisitos

- Python 3.10 ou superior.
- Pip.
- Conexão com a internet para baixar o modelo Whisper na primeira utilização.

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/cleanthob/audio-transcriber.git
```

### 2. Acesse a pasta

```bash
cd audio-transcriber
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute a aplicação

```bash
python app.py
```

## Formatos de áudio

A interface disponibiliza seleção de arquivos nos seguintes formatos:

- MP3
- WAV
- M4A
- OGG

## Organização dos resultados

As transcrições e os gráficos gerados são armazenados automaticamente na pasta `outputs`, organizados de acordo com o nome do arquivo de áudio processado.

Exemplo:

```text
outputs/
└── nome-do-audio/
    ├── transcription.txt
    └── waveform.png
```

## Objetivo

Projeto desenvolvido para aplicar conhecimentos em Python, processamento de áudio, integração com modelos de inteligência artificial e construção de interfaces gráficas.

---

Desenvolvido por **Cleantho Beltrão**.

[GitHub](https://github.com/cleanthob) · [LinkedIn](https://www.linkedin.com/in/cleantho-beltrao/)
