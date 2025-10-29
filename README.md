# DAG Template Repository

Template para criação de DAGs no Apache Airflow com estrutura modular, reutilizável e preparada para produção. Inclui scripts auxiliares, arquivos estáticos e testes automatizados.

Para detalhes completos de uso e boas práticas, consulte a documentação oficial: [ct-dataops-docs](https://github.com/StormGeo/ct-dataops-docs)

---

## 📁 Estrutura do Projeto

```
.
├── .github/
│   ├── CODEOWNERS
│   └── pull_request_template.md
├── dags/
│   └── dag_template.py
├── scripts/
│   └── template.py
├── statics/
│   └── yaml_template.yaml
├── tests/
│   └── test_dag_template.py
├── .gitignore
├── README_template.md
└── requirements.txt
```

- `.github/`: Configurações de contribuição e templates para pull requests.
- `dags/`: DAG principal de exemplo, base para novos fluxos.
- `scripts/`: Scripts auxiliares da DAG.
- `statics/`: Arquivos YAML e outros estáticos usados na DAG.
- `tests/`: Testes automatizados com `pytest`.
- `requirements.txt`: Dependências Python do projeto.

---

## 🚀 Como Usar

1. Ao criar um novo repositório, selecione a opção **Repository template** e escolha `StormGeo/ct-dag-template`.

2. Crie um ambiente virtual e instale as dependências:

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS:**
```bash
python -m venv venv
source venv/bin/activate
```

3. No seu editor de código, edite `dag_template.py` com a lógica do seu fluxo.
4. Utilize os scripts auxiliares e arquivos YAML conforme necessidade.
5. Para validar a estrutura:
```bash
pytest tests/
```

---

## 🚫 Git Ignore
O arquivo `.gitignore` já está configurado para ignorar arquivos temporários, ambientes virtuais e caches, porém se necessário adicone mais execções.
