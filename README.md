
# Project Ascend – Personal Portfolio

A personal ecosystem to organise, track and showcase my professional journey, technical skills, projects, and continuous career development.

## 1. Repository Setup

Clone the GitHub repository and navigate to the project directory:

```bash
git clone <repository-url>
cd Personal_Portfolio
```

## 2. Development Environment Setup

The project uses WSL 2 with Ubuntu as the primary development environment.

### 2.1 Node.js and npm Setup

Install NVM:

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
```

Reload the shell configuration:

```bash
source ~/.bashrc
```

Install and configure Node.js 24 LTS:

```bash
nvm install 24
nvm use 24
nvm alias default 24
```

Verify the installation:

```bash
node --version
npm --version
```

### 2.2 Python and uv Setup

Install uv:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Reload the shell configuration:

```bash
source ~/.bashrc
```

Verify the installation:

```bash
python3 --version
uv --version
```

## 3. Frontend Setup

The frontend is built using Next.js, React, TypeScript and Tailwind CSS.

From the repository root, initialise the Next.js application:

```bash
npx create-next-app@latest frontend
```

Navigate to the frontend directory:

```bash
cd frontend
```

Start the development server:

```bash
npm run dev
```

Access the frontend at:

`http://localhost:3000`

## 4. Backend Setup

The backend uses Python, FastAPI and Uvicorn.

From the repository root, initialise the backend directory:

```bash
mkdir backend
cd backend
```

Initialise the Python project:

```bash
uv init --python 3.12
uv python install 3.12
uv sync
```

Install backend dependencies:

```bash
uv add fastapi "uvicorn[standard]"
```

Start the FastAPI development server:

```bash
uv run uvicorn main:app --reload
```

Access the backend at:

`http://127.0.0.1:8000`

## 5. Project Structure

```text
Personal_Portfolio/
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── package-lock.json
│
├── backend/
│   ├── main.py
│   ├── pyproject.toml
│   ├── uv.lock
│   └── .venv/ 
│
├── .gitignore
└── README.md
```


