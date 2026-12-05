# Mapa de Prompts, Aprobaciones y Plan de Rescate

## Mapa de flujo (Google Antigravity)
| Prompt | Rol / Skill | Entrega esperada | Quién aprueba |
| :--- | :--- | :--- | :--- |
| **0** | Coordinador | `AGENTS.md`, `BITACORA.md` y 7 skills en `.agents/skills/` | Equipo (verificar archivos) |
| **1** | `/experto` | `NEGOCIO.md` | Equipo (lee y ajusta reglas) |
| **2 y 3** | `/analista` | `SPEC.md` (y resolución de preguntas abiertas) | Dueño del producto |
| **4** | `/arquitecto` | `PLAN.md` (máx. 12 tareas) | Equipo |
| **5** | `/plan` (`datos` -> `backend` -> `frontend`) | Historia 1 funcionando | Verificador (con clics) |
| **6 y 7** | `/tester` y corrección | `QA.md` y correcciones puntuales | Verificador |
| **8** | `/plan` (`datos` -> `backend` -> `frontend` + `tester`) | Historia 2 funcionando | Verificador |
| **9** | `/frontend` | Pulido visual sin tocar lógica ni rutas | Verificador (PC y celular) |

## Solución rápida de fallas comunes
- **No aparecen los comandos `/`:** Abre una conversación nueva dentro del mismo proyecto o escribe `Usa la skill analista para...`.
- **Un agente tarda más de 5 minutos o se desvía:** Detén la ejecución, corrige el archivo manualmente o apóyate en los archivos base de `insumos/`.
- **Error al correr `python app.py`:** Copia el error de la terminal y usa `/backend Al ejecutar python app.py sale este error: [ERROR]. Corrígelo sin cambiar SPEC.md.`
- **Se acabó el cupo de Antigravity:** Cambia a otra cuenta personal de Gmail mayor de 18 años y abre la misma carpeta local `mi-proyecto` (los archivos están en tu PC).
- **No se reconoce `python`:** Usa `py app.py` o reinstala Python marcando *Add python.exe to PATH*.
