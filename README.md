# Demographic Data Analyzer

Implementação completa do projeto **Demographic Data Analyzer** (freeCodeCamp).

## Ficheiros
- `demographic_data_analyzer.py` – função `calculate_demographic_data()` com Pandas. Faz download automático do dataset se necessário.
- `main.py` – executa a função e corre testes se existirem.
- `test_module.py` – testes unitários equivalentes aos do FCC.
- `requirements.txt` – dependências.

## Como correr
```bash
pip install -r requirements.txt
python3 main.py
```

Se o ficheiro `adult.data.csv` não existir localmente, será descarregado automaticamente de um mirror público do UCI. Se estiver sem internet, coloca manualmente o ficheiro na raiz do projeto com esse nome.

## O que a função devolve
Um dicionário com:
- `race_count` (Series)
- `average_age_men` (float, 1 casa decimal)
- `percentage_bachelors` (float, %)
- `higher_education_rich` (float, %)
- `lower_education_rich` (float, %)
- `min_work_hours` (int)
- `rich_percentage` (float, %)
- `highest_earning_country` (str)
- `highest_earning_country_percentage` (float, %)
- `top_IN_occupation` (str)
