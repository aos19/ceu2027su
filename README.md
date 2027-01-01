# ✨ Céu de Fogos de Artifício Personalizados — Nosso Céu de 2027

Aplicação web **mobile-first** feita para surpreender no Réveillon, pronta tanto para abrir diretamente no navegador (`index.html`) quanto para publicar como um link compartilhável usando **Streamlit Community Cloud** (`app.py`).

## 📁 Arquivos do Projeto

- `index.html` — Aplicação completa em HTML5 `<canvas>`, CSS (glassmorphism, responsividade mobile) e Web Audio API (piano suave + efeitos sonoros realistas de fogos, sem precisar de links externos).
- `app.py` — Wrapper do Streamlit que esconde a interface padrão e exibe o aplicativo em tela cheia no celular (com detecção automática de foto e música opcionais).
- `requirements.txt` — Dependência única (`streamlit`).

## 💖 Personalização Opcional (Foto, Música e Mensagens)

- **Foto do casal na Carta Final:** basta colocar um arquivo chamado `foto.jpg` (ou `foto.png` / `foto.webp`) nesta mesma pasta. O `app.py` embute automaticamente dentro da moldura circular dourada da carta!
- **Música de vocês:** basta colocar um arquivo chamado `musica.mp3` (ou `.m4a` / `.ogg` / `.wav`) nesta mesma pasta. Se não colocar, o app já toca um piano instrumental calminho gerado na hora.
- **Textos, frases e vale-presente:** edite o bloco `const CONFIG = { ... }` dentro do `<script>` no arquivo `index.html`.

## 🚀 Como Publicar no Streamlit e Enviar o Link

1. Crie um repositório no **GitHub** (pode ser público ou privado).
2. Envie os arquivos `app.py`, `index.html` e `requirements.txt` (e opcionalmente `foto.jpg` / `musica.mp3`).
3. Acesse [https://share.streamlit.io](https://share.streamlit.io) e entre com sua conta do GitHub.
4. Clique em **Create app** -> **Yup, I have an app**.
5. Escolha o repositório, a branch (`main`) e o arquivo principal `app.py`.
6. Clique em **Deploy!** e aguarde ~1 minuto.
7. Copie a URL gerada (`https://seu-app.streamlit.app`) e envie para ela!

> **Dica:** Para testar localmente antes de enviar, abra o terminal nesta pasta e rode:
> ```bash
> pip install -r requirements.txt
> streamlit run app.py
> ```
