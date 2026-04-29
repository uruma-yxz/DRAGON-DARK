# 🐉 Dragon Dark

<p align="center">
<img width="300" height="250" alt="imagem" src="https://github.com/user-attachments/assets/46d833db-31c4-42e6-a3e7-02976e75b52e" />
</p>

---
Sistema web simples para envio e armazenamento de dados via API.

> Projeto feito com FastAPI + HTML + JavaScript

---

## 🚀 Funcionalidades

- Interface moderna com design dark
- Formulário com validação em tempo real
- Máscara automática nos campos
- Envio de dados via API
- Armazenamento em arquivo JSON
- Visualização dos dados em `/cc`

---

## 🧱 Tecnologias usadas

- Python (FastAPI)
- HTML5
- CSS3
- JavaScript (Vanilla)
- JSON (armazenamento local)

---

## 📁 Estrutura do projeto

```
/src
/model
/rotus
/html
index.html
/database
cc.json
main.py
```

---

## ▶️ Como rodar o projeto

### 1. Instalar dependências
```bash
pip install fastapi uvicorn
2. Rodar o servidor
python main.py
3. Acessar no navegador
http://localhost:8000
```

📡 Endpoints
GET /

Retorna a página principal

POST /sendCC

Envia os dados do formulário

GET /cc

Retorna os dados salvos em JSON

⚠️ Observação

Este projeto é para fins educacionais e testes locais.
