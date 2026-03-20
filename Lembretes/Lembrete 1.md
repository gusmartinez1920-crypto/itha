A configuração que montamos garante que o framework **ITHA** seja portátil, reprodutível e capaz de rodar inteligência artificial de ponta (como o **Llama 3**) localmente na sua máquina, sem depender de nuvem ou chaves de API pagas.

Aqui está o detalhamento de como essa infraestrutura funciona:

### 1. O "Coração": Docker Compose

Pense no Docker como "caixas" (contêineres) que contêm tudo o que o projeto precisa para rodar. No diretório `d:\Suellen\ITHA\docker\`, temos o arquivo `docker-compose.yml` que orquestra duas dessas caixas:

- **Serviço `ollama`**: Esta caixa roda o servidor do Ollama. Ela é configurada para baixar e servir o modelo `llama3`. Usamos volumes para que, quando você baixar o modelo uma vez, ele fique salvo permanentemente no seu disco.
- **Serviço `itha-pipeline`**: Esta caixa contém o código Python do ITHA. Ela instala todas as bibliotecas necessárias (RDkit, DSPy, Pandas, Matplotlib) automaticamente.

### 2. Integração Inteligente (Ollama + DSPy)

O projeto utiliza o **DSPy**, que é o motor que gera o raciocínio para Ishikawa, TRIZ, etc. A integração funciona assim:

- **Rede Interna**: Dentro do Docker, o serviço de código consegue "falar" com o serviço de IA através do nome da rede. O endereço configurado é `http://ollama:11434`.
- **Arquivo `.env`**: Na raiz do projeto, existe um arquivo de configuração que diz ao sistema: _"Use o Ollama local por padrão"_. Se você quiser mudar para o Gemini ou GPT-4 no futuro, basta alterar uma linha nesse arquivo sem mexer no código.

### 3. Como você usa na prática?

Para rodar todo o sistema real (não o mock), você só precisa de dois comandos no terminal (dentro da pasta `docker`):

1. **`docker compose up -d ollama`**: Inicia o servidor de IA em segundo plano.
2. **`docker compose run itha-pipeline`**: Inicia a análise ITHA. O sistema irá:
    - Ler os compostos químicos.
    - Pedir ao Llama 3 (via Ollama) para fazer as análises.
    - Gerar os diagramas PNG e os relatórios JSON.
    - Criar as seções LaTeX prontas para o seu artigo.

### 4. Vantagens desta configuração:

- **Privacidade Total**: Seus dados químicos e pesquisas nunca saem do seu computador.
- **Consistência**: O código rodará exatamente da mesma forma hoje ou daqui a um ano, pois o ambiente Docker é "congelado".
- **Custo Zero**: Como o Ollama roda localmente, você não paga por tokens de API.

O framework está pronto para sair dos testes simulados (Mock) e processar dados reais assim que você iniciar os contêineres!