# 🤖 Build Your Own LLM API with FastAPI & Transformers

Ever wondered how large language models like ChatGPT work under the hood?  
This project helps you spin up your own **mini LLM API** — right on your machine — using **FastAPI**, **Hugging Face Transformers**, and a lightweight model from **Meta**.

Whether you're learning, building a side project, or just curious — you're welcome here! 🙌

---

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Friendly%20API-green?logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)
![Hugging Face](https://img.shields.io/badge/🤗-Transformers-orange)
![License](https://img.shields.io/github/license/your-username/llm-api-starter)

---

## 🌟 What You'll Get

✅ A REST API that turns prompts into AI-generated text  
✅ A lightweight LLM that runs **locally** (no cloud needed!)  
✅ All set up with Docker — just build and run  
✅ Easy to customize and expand

---

## 💡 Why This Project?

- **No GPU? No problem.** Uses `facebook/opt-125m` — small, fast, and great on CPU.
- **Beginner-friendly.** Clear structure, simple API, and ready to hack on.
- **Fun to tinker with.** Great for learning how LLMs + APIs work together.

---

## 🛠 How to Run It

1. **Clone this repo**

    ```bash
    git clone https://github.com/your-username/llm-api-starter.git
    cd llm-api-starter
    ```

2. **Build the Docker image**

    ```bash
    docker build -t llm-api .
    ```

3. **Start the API server**

    ```bash
    docker run -p 8000:8000 llm-api
    ```

4. **Send a prompt**

    ```bash
    curl -X POST http://localhost:8000/generate \
      -H "Content-Type: application/json" \
      -d '{"prompt": "Once upon a time", "max_tokens": 40}'
    ```


## 🤝 Thanks & Credits

🤗 Hugging Face
 for the model and Transformers library

🧪 FastAPI
 for making API building fun

🧠 Meta AI
 for the OPT model family

 ## 📝 License

This project is licensed under the [MIT License](LICENSE) — you're free to use, learn from, and build on it however you'd like!
