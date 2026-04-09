import os

def upload():
    print("📤 Subiendo cambios a GitHub...")
    os.system("git add .")
    os.system("git commit -m 'Resultados del challenge - NLP Glassdoor'")
    os.system("git push origin main")
    print("✅ ¡Todo arriba!")

if __name__ == "__main__":
    upload()
    