# Exercício 9.3 - Nuvem

Aplicação **Hello World** feita com Flask e publicada na nuvem usando **Azure App Service** com pipeline de **CI/CD pelo GitHub Actions**.

## Executar localmente

```bash
pip install -r requirements.txt
python app.py
```

Acesse:

```text
http://127.0.0.1:5000
```

## Azure App Service

Startup command recomendado:

```bash
gunicorn --bind=0.0.0.0 --timeout 600 app:app
```

## Entregáveis

- Link do repositório GitHub:
- Link da aplicação online:
