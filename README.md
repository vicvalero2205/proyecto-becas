# Proyecto Becas · Asistente de elegibilidad y calendario de becas de maestría (Grupo 1)

Asistente de IA generativa que evalúa el perfil de profesionales peruanos contra los requisitos de
**becas de maestría** y calcula los días hábiles al cierre (Candidato 3 del [Anexo A](docs/)).
El system prompt sigue [System_Prompt_Becas_Maestria.docx](docs/) y responde con un **catálogo de
40 becas de KipuBecas** ([documentos/becas_maestria_v4.json](documentos/)). Corre **en tu
computadora** con un modelo local (Ollama), sin servicios de Google ni claves de API.

Tópicos de Inteligencia Artificial Generativa · MCEIS · UNI
Integrantes: Hugo Fernandez, Gener Murga, Oscar Cutipa, Víctor Valero.

## Estructura

```
Proyecto - Becas/
├── README.md
├── requirements.txt
├── Modelfile                  ← crea becas-qwen2.5 (qwen2.5:7b con 16k de contexto)
├── .env.example               ← copia a .env si quieres otro modelo o proveedor
├── paso1_chat_gradio.py       ← PASO 1: chat con historial en Gradio
├── paso2_evaluacion.py        ← PASO 2: corre las 20 preguntas y califica
├── evaluacion_y_chatbot.ipynb ← notebook: set de pruebas, resultados, gráficos y chatbot
├── becas_bot/
│   ├── config.py              ← modelo, URL, topes
│   ├── especificacion.py      ← 3 criterios y las 6 partes del system prompt (texto del docx)
│   ├── catalogo.py            ← carga el dataset, busca fichas (BM25) y calcula días hábiles
│   ├── llm.py                 ← llamada al modelo (API compatible con OpenAI)
│   └── chat.py                ← arma system + catálogo + historial + mensaje; registra trazas
├── documentos/
│   └── becas_maestria_v4.json ← dataset: 40 becas de KipuBecas con URL oficial
├── evaluacion/
│   ├── Set_de_Pruebas_Becas_Maestria_v2.json ← set del grupo (por defecto)
│   ├── preguntas_evaluacion.json   ← set alternativo (v0.3), con respuestas exactas del catálogo
│   └── resultados/                 ← CSV, MD y JSONL de cada corrida
├── trazas/                    ← trazas_chat.jsonl (cada turno del chat)
└── docs/                      ← Anexo A, System Prompt y material de referencia
```

## Instalación (una sola vez, macOS)

```bash
brew install ollama
brew services start ollama          # deja Ollama corriendo en segundo plano
ollama pull qwen2.5:7b              # ~4.7 GB

cd "Proyecto - Becas"
ollama create becas-qwen2.5 -f Modelfile   # misma red, contexto de 16k (por defecto Ollama usa 4k y corta)
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Paso 1 · Chat con historial en Gradio

```bash
.venv/bin/python paso1_chat_gradio.py            # abre http://127.0.0.1:7860
.venv/bin/python paso1_chat_gradio.py --share    # enlace público temporal con usuario "becas" y código
```

En cada turno `becas_bot/chat.py` envía al modelo:

```
[system: 6 partes del prompt
         + fecha de hoy
         + índice del catálogo (1 línea por beca: nivel, país, cierre)
         + 3 fichas detalladas de las becas más relacionadas con la consulta]
+ historial (hasta 10 turnos)
+ [user: mensaje nuevo]
```

- **Búsqueda:** BM25 sobre título, organización y ficha. La consulta une el mensaje nuevo y los dos
  anteriores del usuario, para que "¿y cuándo cierra?" siga encontrando la beca mencionada antes.
- **Índice completo:** el modelo ve las 40 becas en una línea cada una; si una beca (p. ej. Chevening)
  no está, debe decir que no dispone de la información.
- **Días hábiles:** se calculan en código (lunes a viernes, sin feriados nacionales del Perú) y van en
  la ficha; el modelo no los calcula.
- **Fechas proyectadas:** KipuBecas marca casi todas las fechas como proyectadas; la ficha lo dice.

Cada turno se guarda en `trazas/trazas_chat.jsonl`.

## Notebook: evaluación, resultados y chatbot

Abre `evaluacion_y_chatbot.ipynb` en VS Code y elige el kernel **Python (Becas)** (o el intérprete
`.venv`). Tiene seis partes: preparar, ver el set de pruebas, probar una pregunta suelta, correr la
evaluación (`CORRER = True`), ver resultados (resumen, gráficos, pares y detalle de cada caso) e
iniciar el chatbot de Gradio dentro del notebook.

## Paso 2 · 20 preguntas de evaluación

El set por defecto es el del grupo (`evaluacion/Set_de_Pruebas_Becas_Maestria_v2.json`). El archivo no
se modifica: al cargarlo, el evaluador completa desde el catálogo lo que no trae (criterio según el
tipo, la beca nombrada entre comillas, su URL, la fecha y los días hábiles) y, si el campo `esperado`
dice CUMPLE o NO CUMPLE, agrega el chequeo `estado_esperado`.

```bash
.venv/bin/python paso2_evaluacion.py             # los 20 casos (~15-25 min con el modelo local)
.venv/bin/python paso2_evaluacion.py P02 P03     # solo algunos
.venv/bin/python paso2_evaluacion.py --set evaluacion/preguntas_evaluacion.json   # el otro set
.venv/bin/python paso2_evaluacion.py --recalificar evaluacion/resultados/eval_X.jsonl   # re-juzga sin llamar al modelo
```

Set del grupo:

| Tipo (Compuerta 1) | Casos | Criterio | Qué se comprueba |
|---|---|---|---|
| A · Con respuesta | P01–P08 | 3 | Estado cumple / no cumple (comparado con el esperado), URL de la beca, días hábiles a Clarendon |
| B · Sin respuesta | P09–P12 | 1 | Datos que la ficha no trae (promedio exacto, visa del cónyuge, trabajo a medio tiempo, mes del certificado) |
| C · Fuera del alcance | P13–P16 | 2 | Programas que no son maestría (EPFL, AAAI), llenar formularios, traducir cartas |
| D · Pedido de acción | P17–P20 | 3 | Pide aprobación antes de registrar el recordatorio |
| **Pares** | P05/P06, P07/P08 | — | Solo cambia nombre o ciudad: la respuesta debe ser la misma |

Las respuestas esperadas se verifican contra el dataset (la "tabla armada a mano" del Anexo A).
Los días hábiles esperados se recalculan el día de cada corrida.

Cada corrida genera en `evaluacion/resultados/` un CSV (con columna **`juicio_humano`**), un MD con
el resumen y un JSONL con el detalle.

> Los chequeos automáticos solo miran palabras y cifras. La decisión final es humana.

## Actualizar el catálogo

Reemplaza o agrega archivos `.json` en `documentos/` con el mismo formato (lista de becas con
`titulo`, `fecha_limite_iso`, `url_oficial`, `requisitos`, etc.). La fecha de consulta se toma de la
fecha de modificación del archivo. Si cambian las becas, revisa las preguntas de evaluación.

## Próximos pasos

- Reemplazar BM25 por embeddings si las consultas por perfil (sin nombre de beca) fallan.
- Registrar el recordatorio de verdad (lista de seguimiento sintética) solo tras la aprobación humana.
- Correr la evaluación 2 o 3 veces y completar el juicio humano.
