# mini-rag-
This is a minimal implementation of the RAG model for question answering

## Requirements 
- python 3.11.2 or later 

### Install Python using MiniConda 

1) Download and install MiniConda from [here](https://www.anaconda.com/download/success?user_state=logged_in&utm_source=platform&utm_medium=homepage_link&utm_campaign=direct_download#)

2) Create a new environment using the following command:
  ```bash
  $ conda create -n mini-rag python=3.11.2
  ```
3) Activate the environment:
  ```bash
  $ conda activate mini-rag
  ```

### (Optional) Setup you command line interface for better readability

  ```bash
  export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$"
  ```
## Installation

 ### Install the required packages
  ```bash
  $ pip install -r requirements.txt
  ```

### Setup the environment variables

  ```bash
  $ cp .env.example .env
  ```
  Set your environment varibles in the `.env` file. Like `OPEN_AI_KEY` value.

### run the fastapi server 
  ```bash
  $ uvicorn main:app --reload --port 5000
  ```