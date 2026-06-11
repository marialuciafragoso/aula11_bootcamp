# aula11_bootcamp
# Aula: Métodos, Atributos e Encapsulamento

Aprofundamento em POO com foco na organização interna de classes, separação de responsabilidades e estrutura de projetos em módulos.

---

## Conceitos da Aula

| Conceito | Descrição |
|---|---|
| **Atributos** | Variáveis que pertencem ao objeto, definidas no `__init__` |
| **Métodos** | Funções que pertencem à classe e operam sobre seus atributos |
| **Encapsulamento** | Organização dos dados e comportamentos dentro da classe, protegendo o estado interno |

---

## Exemplo Prático: CsvProcessor

Foi implementada uma classe `CsvProcessor` que carrega um CSV e permite filtrar por múltiplas colunas e valores simultaneamente, usando recursão para aplicar os filtros em sequência.

### Abordagem sem classe (csv-test.py)

A lógica fica solta no arquivo: carrega o CSV, aplica os filtros diretamente no DataFrame linha por linha. Funciona, mas repete código a cada novo arquivo ou filtro diferente.

### Abordagem com classe (csv_class.py + usar.py)

A lógica é encapsulada na classe `CsvProcessor`, separada em dois arquivos:

- `csv_class.py` — define a classe com seus atributos (`file_path`, `df`, `df_filtrado`) e métodos (`carregar_csv`, `filtrar_por`)
- `usar.py` — importa a classe e a utiliza, sem precisar saber como o filtro funciona por dentro

### Comparação

| | Sem classe | Com classe |
|---|---|---|
| Organização | Tudo no mesmo arquivo | Classe separada do uso |
| Filtros múltiplos | Repete código para cada filtro | Um método resolve qualquer combinação |
| Reuso | Copia e cola para novo CSV | Instancia um novo objeto |
| Validação | Nenhuma | Verifica se colunas e valores batem |

---
