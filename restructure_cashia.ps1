# ============================================
# CASH IA - Script de Reestructuración (versión limpia)
# ============================================

$ErrorActionPreference = "Stop"
$projectPath = "C:\Users\GUSTAVO\Documents\CASH_IA"

Write-Host "Iniciando reestructuración de CASH IA..." -ForegroundColor Green
Write-Host ""

# 1. Crear backup
Write-Host "Paso 1: Creando backup..." -ForegroundColor Cyan
$backupPath = "C:\Users\GUSTAVO\Documents\CASH_IA_backup_$(Get-Date -Format 'yyyyMMdd_HHmmss')"
Copy-Item -Path $projectPath -Destination $backupPath -Recurse
Write-Host "Backup creado en: $backupPath" -ForegroundColor Green
Write-Host ""

# Navegar al proyecto
Set-Location $projectPath

# 2. Renombrar src a app
Write-Host "Paso 2: Renombrando 'src' a 'app'..." -ForegroundColor Cyan
if (Test-Path "src") {
    Rename-Item -Path "src" -NewName "app"
    Write-Host "Renombrado exitosamente" -ForegroundColor Green
} else {
    Write-Host "La carpeta 'src' no existe o ya fue renombrada" -ForegroundColor Yellow
}
Write-Host ""

# 3. Mover carpetas fuera de app
Write-Host "Paso 3: Moviendo carpetas fuera de 'app'..." -ForegroundColor Cyan

if (Test-Path "app\tests") {
    if (!(Test-Path "tests")) {
        Move-Item -Path "app\tests" -Destination "tests"
        Write-Host "tests movido" -ForegroundColor Green
    } else {
        Write-Host "'tests' ya existe en la raíz" -ForegroundColor Yellow
    }
}

if (Test-Path "app\data") {
    if (!(Test-Path "data")) {
        Move-Item -Path "app\data" -Destination "data"
        Write-Host "data movido" -ForegroundColor Green
    } else {
        Write-Host "'data' ya existe en la raíz" -ForegroundColor Yellow
    }
}

Write-Host ""

# 4. Crear nuevas carpetas dentro de app
Write-Host "Paso 4: Creando nuevas carpetas en 'app'..." -ForegroundColor Cyan

$newFolders = @(
    "app\crud",
    "app\ai",
    "app\tasks",
    "app\api\v1"
)

foreach ($folder in $newFolders) {
    if (!(Test-Path $folder)) {
        New-Item -ItemType Directory -Path $folder -Force | Out-Null
        Write-Host "Creado: $folder" -ForegroundColor Green
    } else {
        Write-Host "Ya existe: $folder" -ForegroundColor Yellow
    }
}

Write-Host ""

# 5. Crear carpetas en la raíz
Write-Host "Paso 5: Creando carpetas en la raíz..." -ForegroundColor Cyan

$rootFolders = @(
    "alembic",
    "alembic\versions",
    "scripts",
    "data\uploads"
)

foreach ($folder in $rootFolders) {
    if (!(Test-Path $folder)) {
        New-Item -ItemType Directory -Path $folder -Force | Out-Null
        Write-Host "Creado: $folder" -ForegroundColor Green
    } else {
        Write-Host "Ya existe: $folder" -ForegroundColor Yellow
    }
}

Write-Host ""

# 6. Crear archivos __init__.py
Write-Host "Paso 6: Creando archivos __init__.py..." -ForegroundColor Cyan

$initFiles = @(
    "app\crud\__init__.py",
    "app\ai\__init__.py",
    "app\tasks\__init__.py",
    "app\api\v1\__init__.py"
)

foreach ($file in $initFiles) {
    if (!(Test-Path $file)) {
        New-Item -ItemType File -Path $file -Force | Out-Null
        Write-Host "Creado: $file" -ForegroundColor Green
    } else {
        Write-Host "Ya existe: $file" -ForegroundColor Yellow
    }
}

Write-Host ""

# 7. Mover servicios de IA
Write-Host "Paso 7: Reorganizando servicios de IA..." -ForegroundColor Cyan

$aiMigrations = @{
    "app\services\ai_prediccion_service.py" = "app\ai\predictions.py"
    "app\services\chatbot_service.py" = "app\ai\chatbot.py"
}

foreach ($source in $aiMigrations.Keys) {
    $destination = $aiMigrations[$source]
    if (Test-Path $source) {
        Move-Item -Path $source -Destination $destination -Force
        Write-Host "Archivo movido: $source -> $destination" -ForegroundColor Green
    } else {
        Write-Host "Archivo no encontrado: $source" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "Reestructuración completada exitosamente." -ForegroundColor Green
