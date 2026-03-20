# Guia: Como Iniciar uma Nova Avaliação de Materiais no ITHA

Este guia fornece um passo a passo detalhado para expandir o framework ITHA para novos conjuntos de dados e diferentes tipos de materiais.

---

## Passo 1: Preparação dos Dados (CSV)

O primeiro passo é criar um arquivo CSV contendo a lista de compostos (materiais) que você deseja analisar.

1. Crie um novo arquivo em `input/compounds/seu_novo_caso.csv`.
2. O arquivo deve conter pelo menos uma coluna chamada `name` (ou o nome que você preferir, desde que seja consistente).
3. **Exemplo de estrutura:**

    ```csv
    name,smiles,category
    Composto_A,C(C1C(C(C(C(O1)O)O)O)O)O,Natural
    Composto_B,CC(=O)OC1=CC=CC=C1C(=O)O,Sintético
    ```

---

## Passo 2: Registro do Estudo de Caso (JSON)

Você precisa informar ao framework qual é o problema central que os novos materiais estão tentando resolver.

1. Abra o arquivo `input/case_studies/ishikawa_cases.json`.
2. Adicione um novo objeto à lista com um ID único (ex: `CASE_NEW_MATERIALS`).
3. **Exemplo de configuração:**

    ```json
    {
        "id": "CASE_NEW_MATERIALS",
        "name": "Novos Materiais Sustentáveis",
        "compound_file": "compounds/seu_novo_caso.csv",
        "problem_statement": "A substituição de materiais tradicionais por alternativas de baixo impacto ambiental, mantendo a performance técnica."
    }
    ```

---

## Passo 3: Configuração dos Parâmetros (Opcional)

Se o seu novo caso exigir um nó de processo ou palavras-guia específicas para o HAZOP, você pode ajustar as constantes em `src/config.py`:

* `DEFAULT_NODE`: O ponto do processo industrial onde o material é usado.
* `HAZOP_GUIDE_WORDS`: Lista de desvios (Ex: MORE, LESS, NONE).

---

## Passo 4: Execução do Pipeline

Agora você pode rodar a análise completa via linha de comando ou Docker.

### Via Python Local

```bash
python process/itha_pipeline.py --case CASE_NEW_MATERIALS
```

*Dica: Use `--limit X` para testar apenas os primeiros X compostos.*

### Via Docker

Atualize o comando no `docker-compose.yml` ou execute diretamente:

```bash
docker compose run itha-pipeline python process/itha_pipeline.py --case CASE_NEW_MATERIALS
```

---

## Passo 5: Consolidação dos Resultados

Após o término da execução (100% complete), consolide os novos dados no relatório final:

```bash
python process/consolidate_results.py
```

Os resultados estarão disponíveis em:
* `output/case_new_materials/`: Relatórios individuais e diagramas.
* `output/consolidation_summary.csv`: Tabela geral de scores.
* `output/final_summary_report.md`: Ranking atualizado.

---

## 🛠️ Dicas para Sucesso

1. **Modelo de LLM**: Certifique-se de que o Ollama está rodando com o modelo configurado no `.env` (ex: `llama3`).
2. **Qualidade do CSV**: Nomes claros de compostos ajudam o agente a buscar/raciocinar melhor sobre propriedades químicas.
3. **Limpeza**: Se quiser recomeçar um caso, apague os arquivos na pasta de saída correspondente em `output/`.

---

**Sucesso em sua nova jornada de inovação com o ITHA!**
