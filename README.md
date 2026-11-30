# Raio-X de Planilhas

Aplicação web feita em Python com **Streamlit** e **Pandas** para explorar planilhas Excel (`.xlsx`) e arquivos `.csv` diretamente no navegador, gerando métricas, prévia interativa dos dados e gráficos automáticos.

---

## Funcionalidades

- Upload de arquivos `.csv` e `.xlsx` pela interface web.
- Exibição automática do total de linhas e colunas da planilha.
- Prévia interativa da tabela completa no navegador.
- Gráfico de barras dinâmico para qualquer coluna da planilha:
  - **Colunas numéricas** (ex.: `Valor_Total`, `Quantidade`): exibe o gráfico com os valores da coluna.
  - **Colunas de texto/categoria** (ex.: `Vendedor`, `Cidade`, `Categoria`): conta automaticamente a frequência de cada item e exibe o ranking em barras.

---

## Tecnologias Utilizadas

| Tecnologia | Versão / Papel |
| :--- | :--- |
| **Python** | 3.12 |
| **Streamlit** | Criação da interface web interativa |
| **Pandas** | Leitura e manipulação de planilhas |
| **OpenPyXL** | Suporte à leitura de arquivos Excel (`.xlsx`) |

---

## Estrutura do Projeto

```text
ProjetoBaseStreamlit/
├── app.py                # Código principal da aplicação Streamlit
├── requirements.txt      # Lista de dependências do projeto
├── vendas_exemplo.xlsx   # Planilha fictícia para testes (200 linhas x 16 colunas)
└── README.md             # Documentação do projeto
```

---

## Pré-requisitos

Antes de começar, instale o **Python 3.12**:

1. Acesse [python.org/downloads](https://www.python.org/downloads/) e baixe a versão **Python 3.12**.
2. Durante a instalação no Windows, marque a opção **"Add python.exe to PATH"**.
3. Confirme a instalação abrindo o terminal e executando:

```bash
python --version
```

A saída esperada deve iniciar com `Python 3.12.x`.

> Caso você tenha mais de uma versão do Python instalada no Windows, utilize `py -3.12` no lugar de `python` nos comandos abaixo.

---

## Como Instalar e Rodar Localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/jonathanimolesi/RaioxPlanilha.git
cd RaioxPlanilha
```

*(Alternativamente, baixe o projeto como ZIP no GitHub, extraia a pasta e abra o terminal dentro dela.)*

### 2. Criar o ambiente virtual (Python 3.12)

```bash
python -m venv .venv
```

*(No Windows com múltiplas versões instaladas: `py -3.12 -m venv .venv`)*

### 3. Ativar o ambiente virtual

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\Activate.ps1
```

> Se o PowerShell bloquear a execução de scripts, rode antes:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
> ```

**Windows (Prompt de Comando / CMD):**
```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

Quando o ambiente estiver ativo, o prefixo `(.venv)` aparecerá no início da linha do terminal.

### 4. Instalar as dependências

Com o ambiente virtual ativo, instale as bibliotecas do projeto:

```bash
pip install -r requirements.txt
```

Se preferir instalar apenas os pacotes essenciais manualmente:

```bash
pip install streamlit pandas openpyxl
```

### 5. Executar a aplicação

```bash
streamlit run app.py
```

O navegador abrirá automaticamente em `http://localhost:8501`.

---

## Como Testar

1. Com o app aberto no navegador, clique em **Browse files** e selecione a planilha [vendas_exemplo.xlsx](vendas_exemplo.xlsx) (ou qualquer arquivo `.csv`/`.xlsx` seu).
2. Confira as métricas de linhas e colunas e a tabela de prévia.
3. No seletor **Escolha uma coluna para analisar**, alterne entre:
   - Uma coluna numérica (ex.: `Valor_Total`, `Quantidade`) para visualizar os valores no gráfico.
   - Uma coluna de texto (ex.: `Vendedor`, `Regiao`, `Categoria`) para visualizar a contagem de registros por categoria.

> **Dica sobre arquivos CSV no padrão brasileiro:** arquivos `.csv` exportados pelo Excel em português costumam usar ponto e vírgula (`;`) como separador. Caso precise ler esse formato, ajuste a leitura no `app.py` para `pd.read_csv(file, sep=None, engine="python")`, que detecta automaticamente vírgula ou ponto e vírgula.

---

## Como Publicar no Streamlit Community Cloud

Você pode hospedar esta aplicação gratuitamente usando o **Streamlit Community Cloud** integrado ao GitHub:

1. **Repositório no GitHub:** certifique-se de que os arquivos `app.py` e `requirements.txt` estejam enviados para o seu repositório no GitHub. O arquivo `requirements.txt` informa à nuvem quais bibliotecas instalar.
2. **Acesso à plataforma:** entre em [share.streamlit.io](https://share.streamlit.io) e clique em **Continue with GitHub**.
3. **Criação do App:**
   - Clique em **Create app** (canto superior direito).
   - Selecione **Deploy a public app from GitHub**.
4. **Configuração:**
   - **Repository:** selecione o seu repositório (ex.: `seu-usuario/RaioxPlanilha`).
   - **Branch:** mantenha `main` (ou `master`, conforme o seu repositório).
   - **Main file path:** informe `app.py`.
   - **App URL (opcional):** personalize o endereço público (ex.: `raiox-planilhas.streamlit.app`).
5. **Deploy:** clique em **Deploy** e acompanhe a instalação das bibliotecas em tempo real clicando em **Manage app** (canto inferior direito).
6. **Teste online:** assim que o app abrir, envie uma planilha de exemplo e teste a geração dos gráficos.
7. **Atualização contínua:** sempre que você editar o `app.py` e fizer um novo commit no GitHub (localmente ou direto pelo site), o Streamlit atualiza a aplicação publicada automaticamente em poucos segundos.

---

## Ideias para Evoluir o Projeto

- Adicionar filtros dinâmicos na barra lateral com `st.sidebar` (`selectbox` e `multiselect`).
- Suportar detecção automática de separador em CSV (`sep=None, engine="python"`).
- Explorar outros gráficos nativos do Streamlit: `st.line_chart`, `st.area_chart` e `st.map` (para dados com latitude e longitude).
- Cruzar duas colunas usando `groupby` (por exemplo, somar `Valor_Total` agrupado por `Vendedor`).
