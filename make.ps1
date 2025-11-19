param(
    [string]$target = "help"
)

$python = ".\.venv\Scripts\python.exe"

switch ($target) {

    "data" {
        & $python "src/data/make_dataset.py" `
            --raw_dir "data/raw" `
            --processed_dir "data/processed"
        break
    }

    "train" {
        & $python "src/models/train.py"
        break
    }

    "test" {
        & $python "-m" "pytest" "-q"
        break
    }

    "api" {
        & $python "-m" "uvicorn" "src.api.app:app" "--reload" "--port" "8000"
        break
    }

    "clean" {
        Remove-Item -Recurse -Force "__pycache__" -ErrorAction SilentlyContinue
        Remove-Item -Recurse -Force "src\*\__pycache__" -ErrorAction SilentlyContinue
        Remove-Item -Recurse -Force "data\processed\*.csv" -ErrorAction SilentlyContinue
        break
    }

    default {
        Write-Host "Comandos disponibles:"
        Write-Host "  ./make.ps1 data"
        Write-Host "  ./make.ps1 train"
        Write-Host "  ./make.ps1 test"
        Write-Host "  ./make.ps1 api"
        Write-Host "  ./make.ps1 clean"
        Write-Host "  ./make.ps1 help"
    }
}
