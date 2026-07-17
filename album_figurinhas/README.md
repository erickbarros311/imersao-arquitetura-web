# 📖 Alura Album — Copa do Mundo Tech

Um **álbum de figurinhas digital, interativo e imersivo** que homenageia os maiores nomes da tecnologia mundial e brasileira. Desenvolvido originalmente como parte da **Imersão Julho 2026** da [Alura](https://www.alura.com.br/), o projeto combina a nostalgia dos álbuns físicos com uma interface moderna de estética futurista (cyberpunk) e efeitos avançados de interação.

---

## 🚀 Demonstração Visual e Funcionalidades Core

O **Alura Album** destaca-se por sua atenção aos detalhes visuais e interativos. As principais funcionalidades incluem:

### 📖 1. Efeito Flip-Book Realista (Simulação Física)
*   **Biblioteca base:** Implementado utilizando a biblioteca **[St.PageFlip](https://nodlik.github.io/StPageFlip/)**.
*   **Gestos Personalizados:** Sistema avançado de detecção de arraste (drag-to-flip) por mouse e toque (mobile) com limiar de 10px para prevenir viradas acidentais.
*   **Física de Cantos:** Detecção automática do canto (superior/inferior, esquerdo/direito) mais próximo ao iniciar o arraste para gerar a dobra de papel correspondente.
*   **Transição Otimizada:** Tempo de transição snappier ajustado para **800ms** (contra 1000ms padrão), tornando a navegação ágil e fluida.

### 🌗 2. Sistema de Temas Dinâmico (Dark / Light Mode)
*   **Estética Cyberpunk:** O tema padrão utiliza tons escuros profundos e acentos iluminados (neon).
*   **Tema Claro (Light Mode):** Transição suave para uma paleta amarela vibrante e moderna, totalmente implementada via variáveis CSS nativas.
*   **Persistência local:** Armazenamento automático da preferência do usuário no `localStorage` (`album-theme`), evitando flashes de tema indesejados ao recarregar.

### 🔊 3. Síntese de Áudio Procedural (Web Audio API)
*   **Sem arquivos de áudio externos:** O som de papel sendo virado é gerado **proceduralmente em tempo real** através de código JavaScript.
*   **Como funciona:**
    1.  Criação de um buffer de **ruído branco** misturado com estalos aleatórios simulando a fricção de papel (*paper crackle*).
    2.  Aplicação de um envelope de ganho dinâmico (subida rápida e decaimento exponencial suave).
    3.  Passagem do áudio por um filtro **Bandpass** com uma varredura dinâmica de frequência (sweep de 1500Hz a 350Hz) para simular o som do papel se afastando.
    4.  Filtro **Lowpass** final a 3800Hz para suavizar os harmônicos digitais.
*   **Controle:** Botão de silenciar integrado com ícones visuais responsivos na barra superior.

### 🔌 4. Integração com API Backend (FastAPI)
*   **Carregamento Assíncrono:** O álbum busca as figurinhas ativamente no backend via `fetch` assíncrono.
*   **Fallback Gracioso:** Caso a API backend esteja offline, o álbum carrega normalmente exibindo os espaços (slots) com os nomes e IDs dos colecionáveis, garantindo que a aplicação frontend permaneça 100% funcional.

---

## 🗂️ Estrutura do Projeto

```text
album_figurinhas/
├── backend/
│   ├── figurinhas/          # Banco de imagens das figurinhas (.jpg, .png, etc.)
│   ├── .venv/               # Ambiente virtual Python
│   ├── main.py              # Servidor FastAPI e rotas da API
│   ├── pyproject.toml       # Configurações do Pyrefly
│   └── pyrefly.toml         # Configuração de interpretador Python
└── frontend/
    ├── index.html           # Estrutura HTML do álbum, páginas e botões de controle
    ├── style.css            # Folha de estilos, variáveis de tema e animações customizadas
    ├── app.js               # Lógica de negócio, controle de som, tema e inicialização do PageFlip
    └── README.md            # Arquivo de documentação secundário do frontend
```

---

## ⚙️ Como Executar o Projeto

Você pode rodar apenas o frontend (modo estático/independente) ou o sistema completo (frontend integrado à API).

### 🖥️ 1. Rodando o Frontend (Visualização Rápida)

Como o frontend utiliza JavaScript com recursos modernos (Web Audio e ES Modules), ele deve ser servido a partir de um servidor local.

#### Opção A: Usando Python (Recomendado)
Se você já possui o Python instalado, basta rodar de dentro do diretório do projeto:
```bash
cd frontend
python3 -m http.server 5500
```
Depois, acesse: [http://localhost:5500](http://localhost:5500)

#### Opção B: VS Code Live Server
Se estiver utilizando o VS Code, basta instalar a extensão **Live Server**, abrir a pasta `frontend` e clicar no botão **"Go Live"** no canto inferior direito.

#### Opção C: Usando Live Server do NPM (Linha de Comando)
Caso prefira rodar um servidor de desenvolvimento que recarrega a página automaticamente via terminal, execute na raiz da pasta `frontend`:
```bash
npx live-server --port=5500 --no-browser
```
Depois, acesse: [http://localhost:5500](http://localhost:5500)

> ℹ️ **Nota:** Executando apenas o frontend, os slots das figurinhas exibirão o número e o nome da personalidade técnica, mas as fotos não serão exibidas até que a API backend seja iniciada.

---

### 🐍 2. Rodando o Backend (API de Figurinhas)

O backend é construído em **FastAPI** e serve a API JSON de figurinhas e as imagens estáticas.

#### Passo 1: Ativar o Ambiente Virtual
Navegue até a pasta `backend` e ative o ambiente virtual já configurado no projeto:

**Linux / macOS:**
```bash
cd backend
source .venv/bin/activate
```

**Windows (Command Prompt):**
```cmd
cd backend
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
cd backend
.venv\Scripts\Activate.ps1
```

#### Passo 2: Executar o Servidor FastAPI
Com o ambiente virtual ativado, inicie o servidor usando o `uvicorn`:
```bash
uvicorn main:app --reload --port 8000
```
O servidor estará ativo em [http://localhost:8000](http://localhost:8000). As rotas principais da API são:
*   **GET** `http://localhost:8000/figurinhas` — Retorna a lista de figurinhas cadastradas e seus metadados.
*   **GET** `http://localhost:8000/figurinhas/{id}/imagem` — Retorna de forma dinâmica a imagem correspondente ao ID da figurinha.

Com o backend ativo na porta `8000` e o frontend sendo executado, as figurinhas correspondentes serão carregadas automaticamente no álbum!

---

## 📖 Organização das Páginas do Álbum

O álbum possui 30 figurinhas distribuídas tematicamente em categorias:

| Página | Categoria / Seção | Figurinhas Inclusas |
|:---:|---|---|
| **Capa** | Apresentação | Título com efeito glitch, esfera 3D animada e mini-cards dinâmicos |
| **Pág. 1** | **Inteligência Artificial** | #01 Alan Turing, #02 John McCarthy, #03 Sam Altman, #04 Geoffrey Hinton, #05 Yann LeCun |
| **Pág. 2** | **Python** | #06 Guido van Rossum, #07 Tim Peters, #08 Raymond Hettinger, #09 Travis Oliphant, #10 Wes McKinney |
| **Pág. 3** | **Banco de Dados** | #11 Edgar F. Codd, #12 Larry Ellison, #13 Michael Widenius, #14 Salvatore Sanfilippo, #15 Eliot Horowitz |
| **Pág. 4** | **Sistemas Operacionais** | #16 Linus Torvalds, #17 Dennis Ritchie, #18 Richard Stallman, #19 Bill Gates, #20 Steve Jobs |
| **Pág. 5** | **Brasil Vol. 1** | #21 Paulo Silveira, #22 Guilherme Silveira, #23 Gustavo Guanabara, #24 Maurício Aniche, #25 Andre David |
| **Pág. 6** | **Brasil Vol. 2** | #26 Guilherme Lima, #27 Gi Space Coding, #28 Vinicius Neves, #29 Rafaela Ballerini, #30 Você |
| **Contracapa** | Conclusão | Resumo das categorias, créditos e código de barras decorativo |

---

## 🛠️ Stack Tecnológica

| Camada | Tecnologia | Descrição / Uso |
|---|---|---|
| **Frontend** | HTML5 | Estrutura semântica e esqueleto das páginas do álbum |
| **Frontend** | CSS3 | Variáveis CSS (temas claro/escuro), transições 3D e efeitos cyberpunk |
| **Frontend** | JavaScript (ES6) | Lógica de interação, fetch assíncrono e controle do tocador de som |
| **Frontend** | [St.PageFlip](https://nodlik.github.io/StPageFlip/) | Biblioteca de simulação realista de folheamento de páginas |
| **Frontend** | Web Audio API | Geração de som procedural em tempo real |
| **Backend** | Python 3 | Linguagem base do servidor backend |
| **Backend** | FastAPI | Framework rápido e moderno para criação de APIs RESTful |
| **Backend** | Uvicorn | Servidor ASGI de alta performance para rodar o FastAPI |

---

<p align="center">
  <strong>Desenvolvido para fins didáticos • Imersão Alura • Erick B. Nascimento</strong>
</p>
