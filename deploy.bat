@echo off
:: =========================================================================
:: SCRIPT DE DESPLIEGUE AUTOMÁTICO EN BATCH (.BAT) - LOWESTPRICE
:: =========================================================================

echo === 🚀 INICIANDO CONFIGURACIÓN DE SERVICIOS EN GOOGLE CLOUD ===

:: 1. Solicitar el ID del proyecto de GCP al usuario
set /p PROJECT_ID="🎯 Introduce tu Google Cloud Project ID: "

if "%PROJECT_ID%"=="" (
    echo ❌ El Project ID no puede estar vacio.
    pause
    exit /b
)

:: Configurar el proyecto activo en gcloud
call gcloud config set project %PROJECT_ID%
if %errorlevel% neq 0 (
    echo ❌ Error al configurar el proyecto en gcloud.
    pause
    exit /b
)

echo.
echo 🔹 1. Habilitando las APIs necesarias en tu proyecto...
call gcloud services enable datastore.googleapis.com run.googleapis.com cloudbuild.googleapis.com
if %errorlevel% neq 0 (
    echo ❌ Error al habilitar las APIs de Google Cloud.
    pause
    exit /b
)

echo.
echo 🔹 2. Creando la base de datos Firestore en europe-west1...
:: Intentará crearla. Si ya existe, el comando fallará silenciosamente y continuará.
call gcloud alpha firestore databases create --location=europe-west1 --type=firestore-native
echo ⚠️ Nota: Si la base de datos ya existia en tu cuenta, puedes ignorar el aviso anterior.

echo.
echo 🔹 3. Desplegando el Scraper en Cloud Run Jobs...
call gcloud run jobs deploy lowestprice-scraper-job --source . --tasks 1 --max-retries 1 --region europe-west1 --execute-now
if %errorlevel% neq 0 (
    echo ❌ Error al desplegar el Job en Cloud Run.
    pause
    exit /b
)

echo.
echo =========================================================================
echo ✅ ¡PROYECTO DESPLEGADO CON ÉXITO!
echo 📊 Base de datos: Firestore levantada en europe-west1 (Belgica).
echo 🤖 Cloud Run Job: 'lowestprice-scraper-job' creado y ejecutado.
echo =========================================================================
echo.
pause