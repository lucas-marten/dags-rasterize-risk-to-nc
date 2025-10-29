## DAGs Template

This repository contains the following DAGs:
- `dag_name`: developed to [briefly describe the goal, e.g., extract and load data from model X to the API...].
- `dag_name1`: developed to [briefly describe the goal, e.g., extract and load data from model X to the API...].

## Schedule

- `dag_name`:
  - **Interval**: `@daily`
  - **Execution Time**: 02:00 UTC
  - **Start Date**: YYYY-MM-DD
  - **Catchup**: `False`

- `dag_name1`:
  - **Interval**: `@hourly`
  - **Start Date**: YYYY-MM-DD
  - **Catchup**: `False`

## Structure

```bash
├── dags/
│   └── dag_template.py
├── scripts/
│   └── template.py
├── statics/
│   └── yaml_template.yaml
├── tests/
│   └── test_dag_template.py
├── .gitignore
├── README.md
└── requirements.txt
```
