"""
Start FastAPI backend and serve frontend on localhost
Run with: python run_localhost.py
"""
import subprocess
import time
import os
from pathlib import Path

def main():
    project_dir = Path(__file__).resolve().parent
    
    print("=" * 70)
    print("PLANT DISEASE EDGE-AI - LOCALHOST SERVER")
    print("=" * 70)
    print("\n🚀 Starting services...\n")
    
    # Backend (FastAPI)
    backend_cmd = [
        "uvicorn",
        "backend.app.main:app",
        "--host", "127.0.0.1",
        "--port", "8000",
        "--reload"
    ]
    
    print("📡 Backend API Server:")
    print(f"   Command: {' '.join(backend_cmd)}")
    print("   URL: http://localhost:8000")
    print("   Docs: http://localhost:8000/docs")
    print()
    
    print("🎨 Frontend Dashboard:")
    print("   Open: file:///" + str(project_dir / "frontend" / "index.html"))
    print("   (Updated to fetch from http://localhost:8000/api/demo)")
    print()
    
    print("=" * 70)
    print("\nNote: This requires 'uvicorn' installed.")
    print("Install with: pip install fastapi uvicorn")
    print("\n" + "=" * 70)
    
    # Try to start backend
    try:
        os.chdir(project_dir)
        subprocess.run(backend_cmd)
    except FileNotFoundError:
        print("\n❌ Error: 'uvicorn' not found.")
        print("Install dependencies: pip install fastapi uvicorn")
        return False
    except KeyboardInterrupt:
        print("\n\n✅ Server stopped.")
    
    return True

if __name__ == "__main__":
    main()
