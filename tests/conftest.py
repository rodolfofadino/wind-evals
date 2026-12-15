"""Os testes não mandam traces ao Langfuse.

Sem isso, cada `pytest` com chaves no .env criava traces de teste no projeto
(por exemplo o erro proposital de `test_executar_tool_captura_erro`), que
poluem a análise de erros e a avaliação online.
"""

import os

# Precisa valer antes do primeiro get_client(), que acontece na importação dos módulos do app.
os.environ["LANGFUSE_TRACING_ENABLED"] = "false"
