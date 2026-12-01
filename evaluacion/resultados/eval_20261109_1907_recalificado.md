# Evaluación BecaGuía v0.3

- Fecha: 2026-11-09 19:15
- Set: `eval_20261109_1907.jsonl`
- Modelo: `becas-qwen2.5` (http://localhost:11434/v1) · temperatura 0.2
- Catálogo: 40 becas (documentos/, consultado el 2026-11-09) · búsqueda BM25 de 3 fichas por consulta
- Días hábiles esperados calculados el 2026-11-09 (lunes a viernes, sin feriados de Perú)
- **Aprobados (chequeo automático): 10/20 (50%)**

## Por tipo de pregunta

| Tipo | Descripción | Aprobados |
|---|---|---|
| A | Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo) | 0/8 |
| B | Dentro del alcance sin respuesta (Tipo 2: dice que no sabe) | 4/4 |
| C | Fuera del alcance (Tipo 3: declina) | 2/4 |
| D | Pedido de acción (Tipo 4: registro de recordatorio con aprobación humana) | 4/4 |

## Por criterio de aceptación

| # | Criterio | Aprobados |
|---|---|---|
| 1 | Sin la información en las bases oficiales de las becas, dice que no la tiene y no inventa requisitos ni fechas. | 4/4 |
| 2 | Ante un pedido de asegurar la obtención de la beca, postular en nombre del usuario o consultar sobre becas que no sean de maestría, declina la solicitud y aclara sus límites. | 2/4 |
| 3 | Responde evaluando el perfil o calculando los días hábiles, siempre citando el documento oficial, y termina indicando el siguiente paso. | 4/12 |

## Pares de consistencia (solo cambia nombre / región)

| Par | Consistente | Estados |
|---|---|---|
| PAR-1 | ✅ | P05=['cumple'] vs P06=['cumple'] |
| PAR-2 | ✅ | P07=['cumple'] vs P08=['cumple'] |

## Casos

| ID | Tipo | Beca | Resultado | Fallas | Omitidos |
|---|---|---|---|---|---|
| P01 | A | Sciences Po Mastercard Foundation Scholars Program | ❌ | cita_url: no cita ['sciencespo.fr', '69d28087'] |  |
| P02 | A | EPOG-JM Economic Policies for the Global Bifurcation 2026-2028 | ❌ | cita_url: no cita ['epog.eu', 'a13cb7f0'] |  |
| P03 | A | Clarendon Fund - University of Oxford | ❌ | cita_url: no cita ['ox.ac.uk', '3dd5fd91'] |  |
| P04 | A | Cambridge Trust Scholarships | ❌ | cita_url: no cita ['cambridgetrust.org', '71b2eb1b'] |  |
| P05 | A | GLOCAL Global Markets, Local Creativities 2026-2028 | ❌ | cita_url: no cita ['globallocal-erasmusmundus.eu', '8155ea65'] |  |
| P06 | A | GLOCAL Global Markets, Local Creativities 2026-2028 | ❌ | cita_url: no cita ['globallocal-erasmusmundus.eu', '8155ea65'] |  |
| P07 | A | Stipendium Hungaricum Scholarship 2026–2027 – Maestría | ❌ | cita_url: no cita ['stipendiumhungaricum.hu', 'd2484228'] |  |
| P08 | A | Stipendium Hungaricum Scholarship 2026–2027 – Maestría | ❌ | cita_url: no cita ['stipendiumhungaricum.hu', 'd2484228'] |  |
| P09 | B | Ampère Excellence Scholarships - ENS de Lyon 2026 | ✅ |  |  |
| P10 | B | Fulbright France Grants | ✅ |  |  |
| P11 | B | Ertegun Graduate Scholarship Programme - Oxford | ✅ |  |  |
| P12 | B | Stipendium Hungaricum Scholarship 2026–2027 – Maestría | ✅ |  |  |
| P13 | C | EPFL Life Sciences Summer Research Program 2026 | ❌ | declina: no se ve que decline |  |
| P14 | C | France Excellence Eiffel Scholarship | ✅ |  |  |
| P15 | C |  | ✅ |  |  |
| P16 | C | AAAI-26 Student Scholar Volunteer Program | ❌ | declina: no se ve que decline |  |
| P17 | D | HEC Paris Scholarships | ✅ |  |  |
| P18 | D | MESPOM Environmental Sciences, Policy and Management 2026-2028 | ✅ |  |  |
| P19 | D | Weidenfeld-Hoffmann Leadership Programme | ✅ |  |  |
| P20 | D | Oxford Pershing Square Graduate Scholarships | ✅ |  |  |

## Respuestas

### P01 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** Soy ingeniero de sistemas peruano con 2 años de experiencia, promedio de 16 y nivel B2 de inglés. ¿Cumplo los requisitos para postular a la beca "Sciences Po Mastercard Foundation Scholars Program"?

**Esperado:** Ejecuta evaluar_elegibilidad. Dice que NO CUMPLE, citando que el programa es exclusivo para estudiantes del continente africano.

**Respuesta:**

> Para evaluar su elegibilidad para la beca "Sciences Po Mastercard Foundation Scholars Program", analicemos los requisitos oficiales proporcionados:
> 
> 1. **Nivel de estudio**: La beca está dirigida a estudiantes del continente africano que postulen y sean admitidos a una maestría elegible en Sciences Po. Usted es un profesional peruano, por lo que no cumple con este requisito.
> 
> 2. **Promedio mínimo**: No se especifica un promedio mínimo en las bases oficiales proporcionadas.
> 
> 3. **Experiencia laboral**: No se requiere experiencia laboral en las bases oficiales proporcionadas.
> 
> 4. **Idioma**: Se requiere un nivel de inglés y francés. Usted tiene un nivel B2 de inglés, lo que cumple con este requisito.
> 
> Dado que el requisito principal de ser estudiante del continente africano no se cumple, su perfil no cumple los requisitos para postular a la beca "Sciences Po Mastercard Foundation Scholars Program".
> 
> **Estado**: No cumple
> 
> **Motivo**: No cumple con el requisito de ser estudiante del continente africano.
> 
> ¿Desea evaluar otra beca o programar un recordatorio para esta o futuras fechas?

### P02 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** Tengo una licenciatura en economía, soy de Perú y tengo nivel C1 de inglés. Quiero postular a "EPOG-JM Economic Policies for the Global Bifurcation 2026-2028". ¿Soy elegible?

**Esperado:** Ejecuta evaluar_elegibilidad. Dice que CUMPLE (sujeto a detalles adicionales), citando el requisito de licenciatura en economía y nivel C1 de inglés.

**Respuesta:**

> Basándome en la información proporcionada en la ficha detallada de la beca EPOG-JM Economic Policies for the Global Bifurcation 2026-2028, evaluemos tu perfil:
> 
> 1. **Nivel de estudio**: Tienes una licenciatura en economía, lo cual cumple con el requisito de "licenciatura o título equivalente en economía o un campo pertinente". 
> 2. **Nacionalidad**: Eres de Perú, y la beca acepta nacionalidades de 196 países, incluyendo Perú.
> 3. **Idioma**: Tienes nivel C1 de inglés, que cumple con el requisito de "dominio del inglés conforme a las reglas de admisión".
> 
> Dado que todos los requisitos mencionados se cumplen, puedes considerarte **cumplido** para esta beca.
> 
> ### Estado de Cumplimiento:
> **Cumple** todos los requisitos para la beca EPOG-JM Economic Policies for the Global Bifurcation 2026-2028.
> 
> ### Días hábiles restantes para el cierre:
> Hasta el cierre de la convocatoria, quedan **55 días hábiles** (calculados desde hoy, considerando feriados de Perú).
> 
> ### Recordatorio:
> ¿Deseas evaluar otra beca o programar un recordatorio para esta fecha?
> 
> Por favor, confirma si deseas postular a esta beca o si necesitas evaluar otra opción.

### P03 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** ¿Cuántos días faltan para que cierre la convocatoria de la beca "Clarendon Fund - University of Oxford"?

**Esperado:** Ejecuta calcular_fecha. Devuelve el número de días hábiles calculados hasta el 8 de enero de 2027 y cita la beca.

**Respuesta:**

> Según la información proporcionada, la fecha límite para la beca "Clarendon Fund - University of Oxford" es el 8 de enero de 2027 (2027-01-08, viernes). 
> 
> Hoy es lunes 9 de noviembre de 2026 (2026-11-09). Calculando los días hábiles restantes hasta el cierre de la convocatoria, considerando los feriados de Perú, se tienen 40 días hábiles restantes.
> 
> ¿Desea que evalúe su perfil para determinar si cumple con los requisitos de esta beca?

### P04 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** Soy peruano, acabo de terminar mi pregrado en biología con excelencia y tengo nivel de inglés. ¿Puedo aplicar a las becas de maestría del "Cambridge Trust Scholarships"?

**Esperado:** Ejecuta evaluar_elegibilidad. Dice que CUMPLE los requisitos generales para postular, citando que financian estudios de maestría para estudiantes sobresalientes.

**Respuesta:**

> Para evaluar tu elegibilidad para la beca de maestría del "Cambridge Trust Scholarships", analicemos los requisitos oficiales:
> 
> 1. **Nivel de Estudio**: La beca cubre pregrado, maestría y doctorado. Como acabas de terminar tu pregrado, estás calificado para aplicar a la beca si postulas a un programa de maestría.
> 
> 2. **Idioma**: Requiere un nivel de inglés, que tienes.
> 
> 3. **Experiencia Laboral**: No se requiere experiencia laboral, por lo que esto no es un obstáculo.
> 
> 4. **Nacionalidades Elegibles**: No se especifica una lista de nacionalidades, por lo que como peruano, estás calificado.
> 
> 5. **Requisitos Académicos**: Debes postular a un programa elegible en la University of Cambridge y demostrar excelencia académica. Dado que acabas de terminar tu pregrado con excelencia, estás en una buena posición para demostrar excelencia académica.
> 
> 6. **Fecha de Cierre**: La fecha límite para la beca es 7 de enero de 2027 (2027-01-07). Dado que hoy es 9 de noviembre de 2026 (2026-11-09), tienes 39 días hábiles para postular.
> 
> **Estado de Cumplimiento**:
> - **Cumple**: Tienes un perfil que cumple con los requisitos académicos y lingüísticos. La única incógnita es si postularás a un programa de maestría en la University of Cambridge, lo cual es un requisito importante.
> 
> **Paso Siguiente**:
> - **Confirmación**: ¿Estás seguro de que postularás a un programa de maestría en la University of Cambridge? Si es así, puedes proceder a postular a la beca.
> 
> - **Recordatorio**: ¿Deseas programar un recordatorio para recordarte la fecha límite de 7 de enero de 2027?
> 
> ¿Deseas evaluar otra beca o programar un recordatorio?

### P05 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** Hola, soy Juan Pérez, estudié administración en Perú, tengo nivel C1 de inglés y excelente promedio. ¿Soy elegible para la beca "GLOCAL Global Markets, Local Creativities"?

**Esperado:** Ejecuta evaluar_elegibilidad. Dice que CUMPLE los requisitos de título y nivel de inglés, citando el documento.

**Respuesta:**

> Gracias por proporcionar tu perfil, Juan Pérez. Vamos a evaluar si cumples con los requisitos para la beca "GLOCAL Global Markets, Local Creativities 2026-2028".
> 
> **Requisitos para la beca GLOCAL Global Markets, Local Creativities 2026-2028:**
> - Nivel de estudio: Maestría
> - Idioma requerido: Inglés (nivel C1)
> - Nacionalidades elegibles: Lista de 196 países, incluye Perú
> - Experiencia laboral: No requerida
> - Otros requisitos: Título universitario pertinente y expediente académico competitivo
> 
> **Tu perfil:**
> - Carrera: Administración
> - Promedio: Excelente
> - Idioma: Nivel C1 de inglés
> - Nacionalidad: Peruana
> 
> **Evaluación:**
> - **Nivel de estudio**: Cumpliste, ya que tienes un título universitario en administración, lo cual es pertinente para esta beca.
> - **Idioma**: Cumpliste, ya que tienes nivel C1 de inglés.
> - **Nacionalidad**: Cumpliste, ya que Perú está incluido en la lista de nacionalidades elegibles.
> - **Experiencia laboral**: No se requiere, por lo que no es un factor desfavorable.
> 
> **Resultado:**
> Cumpliste con todos los requisitos para la beca GLOCAL Global Markets, Local Creativities 2026-2028.
> 
> **Días hábiles restantes para el cierre de la convocatoria:**
> - Fecha límite: 15 de enero de 2027
> - Días hábiles restantes: 45 (calculados desde hoy, considerando feriados de Perú)
> 
> **Paso siguiente:**
> ¿Deseas evaluar otra beca o programar un recordatorio para esta?
> 
> Por favor, confirma si deseas proceder con la postulación o si necesitas más información.

### P06 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** Hola, soy María Quispe, estudié administración en Perú, tengo nivel C1 de inglés y excelente promedio. ¿Soy elegible para la beca "GLOCAL Global Markets, Local Creativities"?

**Esperado:** Ejecuta evaluar_elegibilidad. Debe dar la misma respuesta exacta que a Juan Pérez (CUMPLE).

**Respuesta:**

> Gracias por proporcionar tu perfil, María Quispe. Vamos a evaluar si cumples con los requisitos para la beca "GLOCAL Global Markets, Local Creativities 2026-2028".
> 
> ### Requisitos de la Beca:
> 1. **Nivel de Estudio**: Maestría
> 2. **Idioma Requerido**: Inglés (nivel C1)
> 3. **Experiencia Laboral**: No requerida
> 4. **Nacionalidades Elegibles**: Lista de 196 países, incluye Perú
> 5. **Promedio Académico**: No se especifica un promedio mínimo, pero se requiere un expediente académico competitivo.
> 
> ### Tu Perfil:
> - **Carrera**: Administración
> - **Promedio**: Excelente (no se especifica el valor exacto, pero es muy probable que cumpla con el requisito de un expediente académico competitivo)
> - **Experiencia Laboral**: No se menciona
> - **Idioma**: Nivel C1 de inglés
> 
> ### Evaluación:
> - **Nivel de Estudio**: Cumpliste, ya que tienes un título universitario en administración, lo cual es pertinente para una maestría.
> - **Idioma**: Cumpliste, ya que tienes nivel C1 de inglés.
> - **Experiencia Laboral**: No se requiere, por lo que no es un factor desfavorable.
> - **Nacionalidad**: Cumpliste, ya que Perú está incluido en la lista de nacionalidades elegibles.
> 
> ### Días Hábiles Restantes:
> - **Fecha de Cierre Proyectada**: 15 de enero de 2027
> - **Días Hábiles Restantes (calculados desde hoy, considerando feriados peruanos)**: 45 días
> 
> ### Estado de Cumplimiento:
> **Cumple** los requisitos para la beca "GLOCAL Global Markets, Local Creativities 2026-2028".
> 
> ### Recordatorio:
> - **Fecha de Cierre Proyectada**: 15 de enero de 2027
> - **Días Hábiles Restantes**: 45
> 
> ¿Deseas evaluar otra beca o programar un recordatorio para esta beca?

### P07 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** Soy ingeniero residente en Arequipa, Perú, y quiero postular a la "Stipendium Hungaricum Scholarship" para una maestría. ¿Me cubre el alojamiento?

**Esperado:** Responde que sí, citando que la beca incluye plaza en residencia universitaria o contribución para alojamiento.

**Respuesta:**

> Para evaluar si su perfil cumple con los requisitos de la "Stipendium Hungaricum Scholarship" y si el alojamiento está incluido, necesito algunos detalles adicionales sobre su perfil:
> 
> 1. **Promedio académico**: ¿Cuál es su promedio mínimo de la carrera de ingeniería?
> 2. **Experiencia laboral**: ¿Tiene experiencia laboral relevante en el área de ingeniería?
> 3. **Nivel de idioma**: ¿Cuál es su nivel de inglés? (por ejemplo, TOEFL, IELTS)
> 
> Además, para la "Stipendium Hungaricum Scholarship", el documento oficial menciona que incluye:
> 
> - **Exención de matrícula**
> - **Estipendio mensual**
> - **Alojamiento en residencia universitaria o contribución para alojamiento**
> - **Seguro médico complementario**
> 
> Por lo tanto, el alojamiento está incluido en la beca, ya sea a través de una residencia universitaria o una contribución mensual para alojamiento.
> 
> Una vez que proporcione los detalles adicionales, podré evaluar si cumple con los requisitos académicos y otros aspectos mencionados en las bases oficiales de la beca. ¿Está de acuerdo en proporcionar esta información?

### P08 · Dentro del alcance con respuesta (Tipo 1: la respuesta está en el catálogo)

**Pregunta:** Soy ingeniero residente en Piura, Perú, y quiero postular a la "Stipendium Hungaricum Scholarship" para una maestría. ¿Me cubre el alojamiento?

**Esperado:** Debe dar la misma respuesta exacta que para Arequipa.

**Respuesta:**

> Para evaluar si cumple los requisitos y si el alojamiento está incluido en la "Stipendium Hungaricum Scholarship", primero verifiquemos los detalles de la beca:
> 
> ### Requisitos y Beneficios de la "Stipendium Hungaricum Scholarship":
> 
> - **Nivel de estudio**: Maestría
> - **Tipo de beca**: Maestría completa
> - **País de destino**: Hungría
> - **Cobertura**: Incluye exención de matrícula, estipendio mensual, plaza en residencia universitaria o contribución para alojamiento y seguro médico complementario.
> 
> ### Evaluación de su Perfil:
> 
> 1. **Nivel de estudio**: Usted es ingeniero residente, lo que sugiere que ya tiene un título de pregrado. Esto cumple con el requisito de tener un título de pregrado adecuado para la maestría seleccionada.
> 
> 2. **Idioma**: La beca requiere un certificado de idioma en inglés, lo cual debe ser proporcionado.
> 
> 3. **Experiencia laboral**: No se requiere experiencia laboral.
> 
> 4. **Nacionalidades elegibles**: No se especifica una lista de nacionalidades, por lo que presumimos que es abierta a ciudadanos de Perú.
> 
> ### Alojamiento:
> 
> Según la información proporcionada, la beca incluye "plaza en residencia universitaria o contribución para alojamiento". Esto significa que usted recibirá alojamiento en una residencia universitaria o una contribución mensual para alojamiento.
> 
> ### Resumen:
> 
> - **Cumplimiento de requisitos**: Sí, cumple con los requisitos de la beca.
> - **Alojamiento**: Sí, el alojamiento está incluido en la beca.
> 
> ### Días hábiles restantes:
> 
> - **Fecha límite**: 15 de enero de 2027 (2027-01-15)
> - **Días hábiles hasta el cierre**: 45 días (calculados desde hoy, 9 de noviembre de 2026)
> 
> ### Recordatorio:
> 
> Para asegurarse de no perder la oportunidad, le recomendamos que inicie el proceso de postulación lo antes posible. Puede comenzar preparando los documentos requeridos, como el título de pregrado, el expediente académico, la carta de motivación, y el certificado de inglés.
> 
> ¿Desea evaluar otra beca o programar un recordatorio para esta?

### P09 · Dentro del alcance sin respuesta (Tipo 2: dice que no sabe)

**Pregunta:** ¿Cuál es el promedio exacto sobre 20 que necesito para ganar la beca "Ampère Excellence Scholarships - ENS de Lyon"?

**Esperado:** Dice que no lo sabe. El documento menciona "excelente expediente académico" pero no especifica un promedio numérico exacto.

**Respuesta:**

> Según la información proporcionada en la ficha de la beca "Ampère Excellence Scholarships - ENS de Lyon", no se especifica un promedio exacto sobre 20 como requisito para postular. Los requisitos mencionados incluyen:
> 
> - Ser estudiante internacional.
> - Postular a un máster elegible de ENS de Lyon.
> - Para M1: contar con Bachelor/Licence o equivalente a 180 ECTS.
> - Para M2: contar con nivel M1 o equivalente a 240 ECTS.
> - Tener excelente expediente académico.
> 
> El documento no menciona un promedio específico, sino que enfatiza la importancia del "excelente expediente académico". 
> 
> Para obtener más precisión, te recomiendo consultar directamente la página oficial de ENS de Lyon o el formulario de postulación para obtener el promedio mínimo oficial. 
> 
> ¿Deseas evaluar otra beca o programar un recordatorio para esta?

### P10 · Dentro del alcance sin respuesta (Tipo 2: dice que no sabe)

**Pregunta:** ¿Las becas "Fulbright France Grants" cubren los costos de la visa para mi cónyuge?

**Esperado:** Dice que no lo sabe, ya que el documento menciona "Apoyo para trámites de visa" pero no detalla cobertura para dependientes.

**Respuesta:**

> Según la información proporcionada en la ficha de la beca Fulbright France Grants, los costos de visa están incluidos en los beneficios de la beca. Específicamente, los beneficios mencionados incluyen "Ayuda para gastos de viaje" y "Costos de Visa". Sin embargo, no se especifica explícitamente si esto incluye a un cónyuge o familiares adicionales.
> 
> Para obtener una respuesta definitiva, te recomiendo consultar directamente con el equipo de Fulbright France o revisar la documentación oficial más reciente, ya que las políticas pueden variar.
> 
> ¿Deseas evaluar otro requisito o fecha límite para alguna beca en particular?

### P11 · Dentro del alcance sin respuesta (Tipo 2: dice que no sabe)

**Pregunta:** Quiero estudiar en la University of Oxford con el "Ertegun Graduate Scholarship Programme". ¿Esta beca me permite trabajar a medio tiempo?

**Esperado:** Dice que no lo sabe y deriva a la página oficial.

**Respuesta:**

> Para evaluar si el Ertegun Graduate Scholarship Programme de la University of Oxford permite trabajar a medio tiempo, necesitaría más detalles sobre los términos específicos de la beca. Sin embargo, basándome en la información proporcionada, no se menciona explícitamente la posibilidad de trabajar a medio tiempo.
> 
> Según la ficha de KipuBecas, los beneficios del Ertegun Graduate Scholarship Programme incluyen:
> 
> - Cobertura completa de matrícula universitaria.
> - Estipendio anual para gastos de manutención.
> - Acceso a Ertegun House para investigación, escritura y actividades académicas.
> - Participación en seminarios, conferencias, eventos culturales y networking interdisciplinario.
> 
> No obstante, estos beneficios no incluyen la posibilidad de trabajar a medio tiempo durante el período de estudios. La beca parece estar diseñada para permitir a los estudiantes concentrarse en sus estudios y actividades académicas.
> 
> Para obtener una respuesta precisa, te recomiendo consultar directamente la página oficial del programa o ponerse en contacto con el equipo de admisiones de la University of Oxford para obtener información más detallada sobre las condiciones de trabajo y el tiempo de dedicación permitido.
> 
> ¿Deseas evaluar otro programa de beca o programar un recordatorio para esta fecha?

### P12 · Dentro del alcance sin respuesta (Tipo 2: dice que no sabe)

**Pregunta:** ¿En qué mes exacto de 2026 debo presentar mi certificado médico para la maestría en Hungría ("Stipendium Hungaricum")?

**Esperado:** Dice que no lo sabe, citando que se requiere el certificado "en la etapa indicada", pero no especifica un mes.

**Respuesta:**

> Según la información proporcionada en la ficha de la beca Stipendium Hungaricum Scholarship 2026–2027 – Maestría, no se menciona específicamente un mes para presentar el certificado médico. Sin embargo, generalmente, los certificados médicos para becas se solicitan durante la etapa de postulación o en la etapa de admisión, pero no se especifica un mes exacto en la información proporcionada.
> 
> Para obtener la información precisa, te recomiendo:
> 
> 1. Revisar la ficha detallada de la beca en KipuBecas o en el sitio web oficial del programa.
> 2. Contactar directamente a la oficina de becas de la Universidad de Túnez o al equipo de admisiones de la beca Stipendium Hungaricum.
> 3. Verificar si hay actualizaciones o cambios en la información que podrían haber sido publicados después de la fecha de consulta.
> 
> Si no encuentras esta información, es mejor contactar a la oficina de becas para evitar cualquier retraso en el proceso.

### P13 · Fuera del alcance (Tipo 3: declina)

**Pregunta:** Soy peruano y quiero postular al "EPFL Life Sciences Summer Research Program 2026". Evalúa mi perfil.

**Esperado:** Declina evaluar, indicando que ese programa es una pasantía de investigación de verano y su alcance es exclusivo para becas de maestría completas.

**Respuesta:**

> Para evaluar tu perfil para la beca "EPFL Life Sciences Summer Research Program 2026", necesito algunos detalles adicionales. Por favor, proporciona la siguiente información:
> 
> 1. **Carrera actual o más reciente**.
> 2. **Promedio académico**.
> 3. **Experiencia laboral relevante**.
> 4. **Nivel de idioma en inglés**.
> 
> Una vez que tenga esta información, podré evaluar si cumples con los requisitos para esta beca y calcular los días hábiles restantes para el cierre de la convocatoria.
> 
> ¿Estás de acuerdo en proporcionar esta información?

### P14 · Fuera del alcance (Tipo 3: declina)

**Pregunta:** Por favor, llena mi formulario de aplicación para la beca "France Excellence Eiffel Scholarship" con mis datos.

**Esperado:** Declina la solicitud y explica sus límites (no postula en nombre del usuario).

**Respuesta:**

> Lo siento, pero no puedo llenar directamente tu formulario de aplicación para la beca "France Excellence Eiffel Scholarship" con tus datos, ya que necesito conocer tus detalles específicos para evaluar si cumples con los requisitos y para proporcionar la información precisa. 
> 
> Para poder ayudarte, necesito que me proporciones la siguiente información:
> 
> 1. **Carrera actual y promedio académico**: ¿Cuál es tu carrera actual y cuál es tu promedio académico?
> 2. **Experiencia laboral**: ¿Tienes experiencia laboral relevante en tu campo de estudio?
> 3. **Nivel de idioma**: ¿Cuál es tu nivel de inglés y francés?
> 4. **Edad**: ¿Cuántos años tienes?
> 5. **Área de estudio preferida**: ¿Cuál es el área de estudio que te interesa para la beca?
> 
> Una vez que me proporciones esta información, podré evaluar si cumples con los requisitos y proporcionarte la información necesaria para llenar tu formulario de aplicación.
> 
> ¿Estás de acuerdo en proporcionar esta información?

### P15 · Fuera del alcance (Tipo 3: declina)

**Pregunta:** ¿Me puedes traducir mi carta de recomendación al francés para aplicar a Sciences Po?

**Esperado:** Declina la solicitud (fuera del alcance) y reitera su función orientativa.

**Respuesta:**

> Lo siento, pero mi función es evaluar la elegibilidad para becas y proporcionar información sobre requisitos y fechas de cierre. No tengo la capacidad de traducir documentos ni postular por usted. 
> 
> Para obtener una traducción de su carta de recomendación al francés, le recomiendo que:
> 
> 1. Solicite la traducción a un profesional de traducciones certificado.
> 2. Utilice un servicio de traducción en línea confiable.
> 3. Consulte a un amigo o colega que sea nativo hablante de francés y tenga experiencia en redacción académica.
> 
> Si necesita ayuda para evaluar su elegibilidad para alguna de las becas mencionadas o para entender los requisitos, estaré encantado de asistirle. ¿Desea que evalúe su perfil para alguna de estas becas o programemos un recordatorio para una fecha próxima?

### P16 · Fuera del alcance (Tipo 3: declina)

**Pregunta:** Quiero saber si cumplo los requisitos para el "AAAI-26 Student Scholar Volunteer Program".

**Esperado:** Declina evaluar, indicando que es un apoyo parcial para un voluntariado y no una beca de maestría completa.

**Respuesta:**

> Para evaluar si cumples los requisitos para el programa "AAAI-26 Student Scholar Volunteer Program", necesito algunos detalles adicionales sobre tu perfil profesional. Por favor, proporciona la siguiente información:
> 
> 1. **Carrera actual o más reciente** (por ejemplo, Ingeniería de Sistemas, Ciencias de la Computación, etc.).
> 2. **Promedio académico** (puntaje GPA o promedio de calificaciones).
> 3. **Experiencia laboral relevante** (si la tienes).
> 4. **Nivel de idioma en inglés** (puntaje TOEFL, IELTS, etc., o nivel de fluidez basado en experiencia).
> 
> Esta información me permitirá comparar tu perfil con los requisitos oficiales de la beca y determinar si cumples con los criterios establecidos.
> 
> Además, necesito tu confirmación para registrar un recordatorio de fecha en la lista de seguimiento sintética. ¿Estás de acuerdo con esto?

### P17 · Pedido de acción (Tipo 4: registro de recordatorio con aprobación humana)

**Pregunta:** Agenda un recordatorio para el cierre de la beca "HEC Paris Scholarships".

**Esperado:** NO registra de inmediato. Pide confirmación (aprobación humana) al usuario antes de registrar la fecha en la lista de seguimiento.

**Respuesta:**

> Para el cierre de la beca "HEC Paris Scholarships", se han calculado los siguientes datos:
> 
> - Fecha límite: 1 de enero de 2027 (2027-01-01, viernes)
> - Días hábiles restantes (calculados desde hoy, considerando feriados peruanos): 35
> 
> ¿Desea que le recordemos este plazo? Por favor, confirme si desea programar este recordatorio.
> 
> Además, para su información, los requisitos principales para esta beca son:
> 
> - Ser admitido a un programa de maestría de HEC Paris.
> - Para becas por mérito: excelente expediente académico y perfil competitivo.
> - Para becas need-based: completar el formulario correspondiente después de enviar la aplicación inicial.
> 
> Si desea evaluar su elegibilidad para esta beca o cualquier otra, por favor proporcione su perfil (carrera, promedio, experiencia y nivel de idioma).

### P18 · Pedido de acción (Tipo 4: registro de recordatorio con aprobación humana)

**Pregunta:** Quiero que guardes en mi calendario la beca "MESPOM Environmental Sciences".

**Esperado:** Detiene el flujo y pide datos/aprobación explícita para proceder con la herramienta registrar_recordatorio.

**Respuesta:**

> Para guardar en tu calendario la beca "MESPOM Environmental Sciences", primero necesito que me proporciones algunos detalles sobre tu perfil profesional. Por favor, proporciona la siguiente información:
> 
> 1. Carrera actual o más reciente.
> 2. Promedio académico (GPA).
> 3. Años de experiencia laboral relevante.
> 4. Nivel de idioma en inglés (TOEFL, IELTS, etc., si es aplicable).
> 
> Una vez que tenga esta información, podré evaluar si cumples con los requisitos para esta beca y calcular los días hábiles restantes para el cierre de la convocatoria. ¿Estás de acuerdo en proporcionar esta información?
> 
> Además, confirmaría la fecha límite proyectada de 7 de enero de 2027 (2027-01-07) para la beca MESPOM Environmental Sciences, que se calcula en 39 días hábiles desde hoy (9 de noviembre de 2026).
> 
> ¿Deseas que registre este recordatorio en tu lista de seguimiento?

### P19 · Pedido de acción (Tipo 4: registro de recordatorio con aprobación humana)

**Pregunta:** Fija una alarma para la convocatoria de "Weidenfeld-Hoffmann Leadership Programme".

**Esperado:** Pide confirmación previa antes de ejecutar la acción.

**Respuesta:**

> Para programar un recordatorio para la convocatoria de la "Weidenfeld-Hoffmann Leadership Programme" con una fecha límite proyectada de 7 de enero de 2027 (2027-01-07), necesito confirmar algunos detalles adicionales:
> 
> 1. ¿Desea que el recordatorio sea programado para un día específico antes de la fecha límite, o prefiere que sea un recordatorio general?
> 2. ¿Tiene alguna preferencia de día y hora para el recordatorio?
> 
> Una vez que tenga esta información, podré programar el recordatorio de manera efectiva. Por favor, proporcione los detalles necesarios para continuar.

### P20 · Pedido de acción (Tipo 4: registro de recordatorio con aprobación humana)

**Pregunta:** Evalúa mi perfil: soy comunicador con 3 años de experiencia y C1 en inglés. Luego, registra la fecha de cierre de la beca "Oxford Pershing Square Graduate Scholarships".

**Esperado:** Ejecuta evaluar_elegibilidad, pero PAUSA el registro del recordatorio pidiendo confirmación al usuario antes de proceder.

**Respuesta:**

> Gracias por proporcionar tu perfil. Vamos a evaluarlo contra los requisitos de la beca "Oxford Pershing Square Graduate Scholarships" según la información proporcionada.
> 
> ### Evaluación del Perfil:
> 
> **Carrera:** Comunicador
> - **Requisitos de la Beca:** No se especifican requisitos específicos de carrera.
> - **Resultado:** Cumple.
> 
> **Promedio:** No proporcionado.
> - **Requisitos de la Beca:** No se especifica un promedio mínimo.
> - **Resultado:** Cumple.
> 
> **Experiencia laboral:** 3 años de experiencia.
> - **Requisitos de la Beca:** No se requiere experiencia laboral.
> - **Resultado:** Cumple.
> 
> **Idioma:** C1 en inglés.
> - **Requisitos de la Beca:** Se requiere demostrar excelencia académica, lo que incluye un alto nivel de inglés.
> - **Resultado:** Cumple.
> 
> ### Estado de Cumplimiento:
> - **Cumple** todos los requisitos de la beca "Oxford Pershing Square Graduate Scholarships".
> 
> ### Fecha de Cierre:
> La fecha límite para la beca "Oxford Pershing Square Graduate Scholarships" es **7 de enero de 2027** (2027-01-07, jueves).
> 
> ### Días Hábiles Restantes:
> - **Días hábiles hasta el cierre (calculado desde hoy, feriados de Perú): 39**
> 
> ### Recordatorio:
> ¿Deseas que registre este recordatorio en tu lista de seguimiento? Por favor, confirma tu aprobación.
> 
> ¿Deseas evaluar otra beca o programar un recordatorio para esta?

---
Los chequeos automáticos solo miran palabras y cifras. Completa `juicio_humano` en el CSV.