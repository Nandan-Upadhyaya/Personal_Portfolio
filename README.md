# Personal_Portfolio

1. Clone the GitHub repository and navigate to the project directory:
git clone <repository-url>

2. Follow the below steps for Node and npm setup (In WSL terminal):
-> Install NVM:
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
-> Reload the shell configuration:
source ~/.bashrc
-> Install the latest Node.js LTS release:
nvm install --lts
nvm use --lts
-> Install and configure Node.js 24 LTS as the default version:
nvm install 24
nvm use 24
nvm alias default 24
-> Verify Node.js and npm
node --version
npm --version

3. Set up Next.js:
npx create-next-app@latest frontend

4. Install uv:
curl -LsSf https://astral.sh/uv/install.sh | sh

5. Inside backend directory:
uv init --python 3.12 
uv python install 3.12
uv sync











