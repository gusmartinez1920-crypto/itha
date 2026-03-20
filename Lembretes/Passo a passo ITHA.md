O projeto foi criado em **`d:\Suellen\ITHA\`** e está pronto para ser executado. Como combinamos que o foco seria o uso com **Docker** e **Ollama local**, aqui está o passo a passo detalhado para você rodar a análise completa:

### Passo 1: Preparação

1. Certifique-se de que o **Docker Desktop** está aberto e rodando no seu Windows.
2. Abra um terminal (PowerShell ou Prompt de Comando).

### Passo 2: Navegar até a pasta do projeto

No seu terminal, digite o seguinte comando para entrar na pasta do Docker do ITHA:

powershell

cd d:\Suellen\ITHA\docker

### Passo 3: Iniciar o Servidor de IA (Ollama)

Vamos subir apenas o serviço do Ollama primeiro para garantir que a IA está pronta:

powershell

docker compose up -d ollama

_Isso vai baixar a imagem do Ollama e iniciá-la em segundo plano._

### Passo 4: Garantir que o Modelo (Llama 3) está presente

(Opcional, mas recomendado na primeira vez) Execute este comando para ter certeza de que o Ollama baixou o modelo Llama 3:

powershell

docker exec -it ollama ollama pull llama3

### Passo 5: Rodar o Pipeline ITHA

Agora, vamos disparar a análise completa (Ishikawa -> TRIZ -> HAZOP -> AHP). Este comando vai processar todos os compostos da sua biblioteca:

powershell

docker compose up itha-pipeline

_O sistema vai analisar cada substância, gerar os diagramas de causa raiz e as estratégias de inovação._

---

### Onde encontro os resultados?

Assim que o comando do Passo 5 terminar, você poderá ver tudo o que foi gerado na pasta **`d:\Suellen\ITHA\output\`**:

1. **Diagramas Fishbone**: Em `output/ishikawa/figures/` (Arquivos PNG).
2. **Relatórios de Inovação**: Em `output/triz/reports/` (Arquivos JSON).
3. **Análise de Risco**: Em `output/hazop/reports/`.
4. **Manuscrito Científico**: Em `output/latex/sections/`. Você terá arquivos 
    
    ![](vscode-file://vscode-app/c:/Users/Administrador/AppData/Local/Programs/Antigravity/resources/app/extensions/theme-symbols/src/icons/files/tex.svg)
    
    .tex prontos para copiar e colar no seu documento LaTeX.

**Dica**: Se você quiser rodar apenas testes rápidos sem usar IA real (para testar a visualização, por exemplo), você pode rodar os scripts de "mock" que deixamos na pasta `process/` usando o Python local da sua máquina. Mas o comando acima via Docker é o que gera os **resultados reais para o seu artigo**.