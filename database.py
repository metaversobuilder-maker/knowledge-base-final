"""
Knowledge Base - Base de datos de conocimiento
"""
import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional

DB_PATH = "C:/Users/moncl/.openclaw/workspace/knowledge/knowledge.db"

def init_db():
    """Inicializar base de datos"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute("""
        CREATE TABLE IF NOT EXISTS topics (
            id TEXT PRIMARY KEY,
            tema TEXT NOT NULL,
            dominio TEXT,
            hipotesis TEXT,
            resumen TEXT,
            conclusion TEXT,
            score_calidad REAL DEFAULT 0,
            fecha TEXT,
            content TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

def add_topic(data: Dict) -> bool:
    """Agregar tema a la base de datos"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        
        c.execute("""
            INSERT OR REPLACE INTO topics 
            (id, tema, dominio, hipotesis, resumen, conclusion, score_calidad, fecha, content)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get("id"),
            data.get("tema"),
            data.get("dominio"),
            data.get("hipotesis"),
            data.get("resumen"),
            data.get("conclusion"),
            data.get("score_calidad", 0),
            data.get("fecha"),
            data.get("content", "")
        ))
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

def get_topics(limit: int = 50) -> List[Dict]:
    """Obtener todos los temas"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    c.execute("SELECT * FROM topics ORDER BY created_at DESC LIMIT ?", (limit,))
    rows = c.fetchall()
    
    topics = [dict(row) for row in rows]
    conn.close()
    return topics

def get_topic(id: str) -> Optional[Dict]:
    """Obtener un tema por ID"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    
    c.execute("SELECT * FROM topics WHERE id = ?", (id,))
    row = c.fetchone()
    
    topic = dict(row) if row else None
    conn.close()
    return topic

def delete_topic(id: str) -> bool:
    """Eliminar tema"""
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("DELETE FROM topics WHERE id = ?", (id,))
        conn.commit()
        conn.close()
        return True
    except:
        return False

# Inicializar
init_db()
