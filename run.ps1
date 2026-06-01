$ollamaExists = [bool](Get-Command "ollama" -ErrorAction SilentlyContinue)
$pythonExists = [bool](Get-Command "python" -ErrorAction SilentlyContinue)

if ($pythonExists -eq $false) {
  Write-Host "PS You do not have Python installed, please install it and restart the script."
  exit 0
} else {
  Write-Host "PS Python is installed, continuing..."
}

if ($ollamaExists) {
  Write-Host "PS Ollama install is found, continuing..."
} else {
  Write-Host "PS Your system does not seem to have ollama installed, ollama is a requirement to run this program. "

  do {$installAnswer = Read-Host "PS Install ollama now? (y/n)"} until ($installAnswer -match '^(y|n)$')
  
  if ($installAnswer -eq "y") {
    Write-Host "PS Starting ollama installation..."

    Invoke-RestMethod "https://ollama.com/install.ps1" | Invoke-Expression
  }
  else {
    Write-Host "PS Ollama is a requirement for this program. Exiting now..."
    exit 0
  }

}


if (Test-Path venv) {
  Write-Host "PS Virtual Env is already setup"
  .\venv\Scripts\Activate.ps1
  pip install -r requirements.txt
} else {
  Write-Host "PS Virtual Env is not setup, creating now..."

  python -m venv venv
  .\venv\Scripts\Activate.ps1
  pip install -r requirements.txt
}

Write-Host "PS Handing off to Python now..."
python main.py