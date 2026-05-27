#!/bin/bash
echo "========================================================"
echo "Iniciando el despliegue automatico de API Taller"
echo "========================================================"

echo "Trayendo la ultima version desde git..."
git pull origin main

echo "Asegurando las dependencias..."
source venv/bin/activate

echo "Reiniciando el motor gunicorn..."
sudo systemctl restart api_taller.service

echo "Despliegue completado con exito. El estado actual es:"
echo "========================================================"
sudo systemctl status api_taller.service
