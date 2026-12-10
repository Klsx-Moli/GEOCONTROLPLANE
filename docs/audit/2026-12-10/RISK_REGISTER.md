# RISK_REGISTER — GEOCONTROLPLANE (2026-12-10)

## YELLOW

**RG-01 · La verificación del repositorio no estaba verificada.** Un validador sin pruebas es un validador en el que hay que confiar. Ahora sus cuatro invariantes están cubiertos, incluido el caso de YAML corrupto que antes escapaba con traza.

**RG-02 · `FILES_CHECKED 24` era un literal.** Estaba escrito a mano: si se añadía un fichero exigido, el informe seguía diciendo 24. Ahora se deriva de la lista.

**RG-03 · Los ficheros nuevos no están en `GEO-MANIFEST.yaml`.** Registrarlos exige ampliar `REQUIRED_FILES` y cambiaría `FILES_CHECKED` de 24 a 28 en toda la documentación que lo cita. **No se ha tocado**: es una decisión de mantenimiento, no un defecto.

## GREEN

**RG-04 · Acciones por etiqueta flotante en el workflow.** `actions/checkout@v4` y `actions/setup-python@v5`. Se mantiene igual que estaba: el repositorio no tiene una política de anclaje por SHA declarada y no es el PR adecuado para introducirla sin decisión.

**RG-05 · Sin alertas de dependencias.** Requiere autorización para activarlas.
