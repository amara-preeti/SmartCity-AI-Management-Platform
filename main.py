#!/usr/bin/env python3
"""
SmartCity AI Management Platform - Universal Unified Entry Point.
Runs the primary backend API, microservices coordinator, and local event orchestrator.
"""
import os
import sys
import uvicorn

def main():
    print("Starting SmartCity AI Management Platform Enterprise Server...")
    backend_dir = os.path.join(os.path.dirname(__file__), "backend")
    sys.path.insert(0, backend_dir)
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)

if __name__ == "__main__":
    main()
