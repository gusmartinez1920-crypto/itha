# Guia de Segurança e Backup do Projeto ITHA

Para garantir que nenhuma parte deste projeto (códigos, resultados, diagramas e documentos) seja perdida, siga estas recomendações.

---

## ☁️ Backup em Nuvem (GitHub)

O projeto já está configurado para sincronizar com o repositório:
`https://github.com/gusmartinez1920-crypto/itha.git`

### Como Salvar seu Progresso Diário

Sempre que fizer alterações ou rodar novas análises, execute os seguintes comandos no terminal:

```bash
git add .
git commit -m "Sincronização de novos resultados"
git push origin main
```

---

## 🔒 Proteção do Arquivo `.env`

O arquivo `.env` contém as configurações de conexão com o Ollama e modelos de IA.
**IMPORTANTE:** Por padrão, ele está no `.gitignore` e não será enviado ao GitHub para sua segurança.

* **Recomendação:** Faça uma cópia manual deste arquivo (`.env.backup`) ou salve as chaves/URLs em um gerenciador de senhas seguro.

---

## 📦 Backup Local Extra

Se você quiser uma cópia física fora do ambiente de desenvolvimento:

1. Compacte a pasta `output/` (que contém todos os 116 arquivos gerados).
2. Salve em um HD externo ou serviço de nuvem pessoal (Google Drive, OneDrive).

---

## 🔄 Recuperação do Projeto

Se você precisar reinstalar o projeto em outra máquina:

1. Clone o repositório:

    ```bash
    git clone https://github.com/gusmartinez1920-crypto/itha.git
    ```

2. Recupere seu arquivo `.env` (conforme passo anterior).
3. Instale as dependências:

    ```bash
    pip install -r requirements.txt
    ```

4. Rode os testes para verificar a integridade:

    ```bash
    pytest tests/
    ```

---

**Com estas práticas, seu trabalho de inovação estará sempre seguro e versionado!**
