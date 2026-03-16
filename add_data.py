import database

# Agregar tema de MCP
mcp_topic = {
    'id': 'mcp-001',
    'tema': 'MCP Model Context Protocol para Claude Code',
    'dominio': 'tech',
    'hipotesis': 'MCP permite extender las capacidades de Claude Code',
    'resumen': 'MCP es un protocolo abierto que permite conectar Claude Code con herramientas externas',
    'conclusion': 'MCP es esencial para maximizar el potencial de Claude Code',
    'score_calidad': 0.95,
    'fecha': '2026-03-15T23:00:00Z',
    'content': 'MCP (Model Context Protocol) es un protocolo abierto desarrollado por Anthropic. Popular MCP Servers: Filesystem, GitHub, PostgreSQL, Memory, Brave Search, Slack, Notion, Docker, AWS.'
}

database.add_topic(mcp_topic)
print('MCP topic added!')

# Agregar ejemplo del usuario
example = {
    'id': '9f2b3a41-8c2e-4e67-91f2-cc7f7a7a1e11',
    'tema': 'Adopción de Rust como backend principal',
    'dominio': 'tech',
    'hipotesis': 'Rust puede reducir costes de infraestructura y errores en producción frente a Node.js.',
    'resumen': 'La investigación analiza rendimiento, madurez del ecosistema y disponibilidad de talento.',
    'conclusion': 'Rust es técnicamente superior en rendimiento y seguridad, pero existe riesgo en contratación y curva de aprendizaje.',
    'score_calidad': 0.87,
    'fecha': '2026-03-04T20:15:00Z'
}

database.add_topic(example)
print('Example topic added!')
