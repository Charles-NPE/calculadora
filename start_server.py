#!/usr/bin/env python3
"""
Script de inicio para la Calculadora Avanzada
Ejecuta el servidor FastAPI con configuración optimizada
"""

import uvicorn
import os
import sys

def main():
    print("🚀 Iniciando Calculadora Avanzada...")
    print("=" * 50)
    
    # Configuración del servidor
    host = "127.0.0.1"
    port = 8000
    
    print(f"📍 Servidor: http://{host}:{port}")
    print("📁 Frontend: frontend/index.html")
    print("=" * 50)
    print("💡 Consejos:")
    print("   - Abre frontend/index.html en tu navegador")
    print("   - Usa Ctrl+C para detener el servidor")
    print("   - El servidor se reiniciará automáticamente al cambiar el código")
    print("=" * 50)
    
    try:
        # Ejecutar el servidor
        uvicorn.run(
            "backend.main:app",
            host=host,
            port=port,
            reload=True,
            reload_dirs=["backend"],
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n👋 Servidor detenido. ¡Hasta luego!")
    except Exception as e:
        print(f"❌ Error al iniciar el servidor: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
