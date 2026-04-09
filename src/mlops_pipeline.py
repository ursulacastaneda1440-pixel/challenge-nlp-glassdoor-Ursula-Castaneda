import os
import subprocess

def run_pipeline():
    print("🚀 Iniciando Pipeline Completo de NLP...")

    # 1. Ejecutar Preprocesamiento (Web Scraping + Limpieza avanzada)
    print("\n--- PASO 1: Preprocesamiento ---")
    subprocess.run(["python", "src/preprocessing.py"])

    # 2. Ejecutar Entrenamiento (Análisis de Sentimientos VADER)
    print("\n--- PASO 2: Análisis de Sentimientos ---")
    subprocess.run(["python", "src/model_training.py"])

    # 3. Ejecutar Evaluación (Generar Gráfica de N-gramas)
    print("\n--- PASO 3: Evaluación y Gráficas ---")
    subprocess.run(["python", "src/evaluation.py"])

    print("\n✅ Pipeline ejecutado con éxito. Todos los resultados están en la carpeta /data")

if __name__ == "__main__":
    run_pipeline()
    