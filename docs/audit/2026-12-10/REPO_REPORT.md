# REPO_REPORT — GEOCONTROLPLANE (2026-12-10)

**Rama base:** `main` en `dce2ab5` ("Snapshot inicial importado desde backup local"). 42 ficheros: 100 % documentación más un validador.

**CI en main:** verde — run `36589366234` (`Validate GEO Control Plane`, 2026-09-29).

## Línea base

| Comprobación | Antes | Después |
|---|---|---|
| `python geo-control-plane/scripts/validate_yaml.py` | `RESULT PASS` | `RESULT PASS` (salida idéntica) |
| Pruebas | **no existían** | **13 pasan** |
| Lint configurado | **no existía** | ruff 0.14.6, 0 hallazgos |
| CI: sistemas | solo `ubuntu-latest` | Ubuntu + Windows |
| CI: versiones de Python | `3.x` (flotante) | 3.11, 3.12, 3.13 |
| CI: pruebas | no se ejecutaban | 6 combinaciones + job de lint |

## Cambios

1. **`validate()` extraída de `main()`** y con raíz parametrizable: es lo que permite probarla contra árboles sintéticos. `FILES_CHECKED` pasa a derivarse del número real de ficheros exigidos (24) en lugar de estar escrito a mano.
2. **YAML malformado ya no produce traza:** devuelve `YAML_PARSE_FAIL <fichero> <ClaseError>` con código 1, coherente con el resto de diagnósticos. Se añade `MANIFEST_FORMAT_FAIL` para un manifiesto que no sea un mapping.
3. **13 pruebas** sobre un árbol con la misma forma que el repositorio: camino feliz, fichero canónico ausente, fichero de repositorio ausente, manifiesto que no registra un fichero, README sin marcadores, YAML roto, manifiesto no-mapping, código de salida del CLI en verde y en rojo, y paridad de marcadores entre los dos README.
4. **`pyproject.toml` + `requirements-dev.txt`** con `requires-python >=3.11`, pytest y ruff anclado.
5. **CI con matriz real** y job de lint (`ruff check` + `ruff format --check`), permisos de solo lectura y cancelación de ejecuciones obsoletas.

## Resumen ejecutivo

El repositorio estaba verde y su problema no era deuda de código: era que su único programa **no se podía probar** (todo vivía en `main()` con la raíz como global) y que CI ejecutaba una parte de lo que el repositorio promete. Ahora hay 13 pruebas, lint configurado y una matriz de 6 combinaciones. La salida del validador no cambia, lo que importa porque cuatro documentos la citan textualmente. Riesgo GREEN. Siguiente acción: revisar el PR #1 y decidir si los ficheros nuevos se registran en `GEO-MANIFEST.yaml`.

## Verificación en CI de esta rama

| Workflow | Run | Resultado |
|---|---|---|
| Validate GEO Control Plane | `48436747467` | **success** |

Medido el 2026-12-10 sobre `agent/Klsx-Moli/GEOCONTROLPLANE/20261210/fase0-baseline`. No es una promesa: es el resultado del pipeline del repositorio sobre estos commits.
