# MiniCode

MiniCode is a lightweight AI coding agent built with the OpenAI API interface using [OpenRouter Models](https://openrouter.ai/).
It can inspect files, read content, execute Python scripts, and write files inside a controlled workspace.

This project was built for learning how tool-calling agents work under the hood.



## ✨ Features

* List files in a directory
* Read file contents (with safety limits)
* Write or modify files inside a sandboxed workspace
* Execute Python files with arguments
* Iterative tool-calling agent loop using OpenAI models



## 🧠 How it works

MiniCode uses OpenAI tool calling to let a model decide when to use functions.

The workflow looks like this:

1. User asks a question
2. Model decides whether it needs tools
3. Python executes requested tools locally
4. Results are sent back to the model
5. The loop continues until a final answer is produced



## 📁 Project structure

```
MiniCode/
│
├── main.py                # Entry point and agent loop
├── call_function.py       # Tool dispatcher
├── prompts.py             # System prompt
│
├── functions/
│   ├── get_files_info.py
│   ├── get_file_content.py
│   ├── write_file.py
│   └── run_python_file.py
│
└── .env                   # API key configuration
```


## 🚀 Example usage

```bash
uv run main.py "how does the calculator render results to the console?"
```

With verbose mode:

```bash
uv run main.py "read the calculator code" --verbose
```


## 🔐 Safety design

* File access is restricted to a controlled working directory
* Path validation prevents directory traversal
* Python execution is sandboxed with a timeout
* File writes are explicitly controlled




## ⚠️ Disclaimer

MiniCode is a learning project and is not intended for production use. It executes code locally, so it should be used in a safe and controlled environment.

