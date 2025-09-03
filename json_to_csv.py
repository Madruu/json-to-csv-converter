import json
import csv

def flatten_dict(d, parent_key='', sep='.'):
    items = []
    if isinstance(d, dict):
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(flatten_dict(v, new_key, sep=sep).items())
            elif isinstance(v, list):
                if all(isinstance(i, dict) for i in v):
                    for idx, sub_v in enumerate(v):
                        items.extend(flatten_dict(sub_v, f"{new_key}{sep}{idx}", sep=sep).items())
                else:
                    for idx, val in enumerate(v):
                        items.append((f"{new_key}{sep}{idx}", val))
            else:
                items.append((new_key, v))
    else:
        items.append((parent_key, d))
    return dict(items)


def json_to_csv(json_file, csv_file):
    with open(json_file, 'r', encoding='utf-8') as f:
        dados = json.load(f)

    while isinstance(dados, list) and len(dados) == 1 and isinstance(dados[0], list):
        dados = dados[0]

    if isinstance(dados, dict):
        dados = [dados]

    dados_flat = [flatten_dict(item) for item in dados]

    colunas = set()
    for item in dados_flat:
        colunas.update(item.keys())
    colunas = list(colunas)

    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=colunas)
        writer.writeheader()
        writer.writerows(dados_flat)

    print(f"CSV file '{csv_file}' generated successfully!")


if __name__ == "__main__":
    json_to_csv(r"path_to_your_json.json", r"path_to_your_csv.csv")
