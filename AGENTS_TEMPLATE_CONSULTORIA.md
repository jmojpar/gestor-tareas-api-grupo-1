# AGENTS.md — Template para Proyectos de Consultoría

> **Propósito:** Definir las reglas y restricciones que Devin debe seguir al trabajar
> con código de cliente en contextos de consultoría. Adaptar las secciones marcadas con
> `[PERSONALIZAR]` según el proyecto específico.

---

## 1. Información del proyecto

| Campo | Valor |
|---|---|
| Cliente | `[PERSONALIZAR]` Nombre del cliente |
| Proyecto | `[PERSONALIZAR]` Nombre o código del proyecto |
| Repositorio | `[PERSONALIZAR]` URL del repositorio |
| Stack principal | `[PERSONALIZAR]` Lenguajes, frameworks, infra |
| Contacto técnico | `[PERSONALIZAR]` Persona de referencia para dudas |

---

## 2. Archivos protegidos — No modificar sin aprobación explícita

Los siguientes archivos y directorios **NUNCA** deben ser modificados por Devin sin
aprobación explícita por escrito del contacto técnico del cliente:

### Configuración de producción
```
[PERSONALIZAR — ejemplos típicos:]
- .env.production
- config/production.*
- settings/prod.py
- docker-compose.prod.yml
- nginx/*.conf (configuraciones de producción)
- *.production.json / *.production.yaml
```

### CI/CD
```
[PERSONALIZAR — ejemplos típicos:]
- .github/workflows/
- .gitlab-ci.yml
- Jenkinsfile
- .circleci/
- bitbucket-pipelines.yml
- azure-pipelines.yml
- deploy/
```

### Infraestructura como código (IaC)
```
[PERSONALIZAR — ejemplos típicos:]
- terraform/
- infrastructure/
- cloudformation/
- pulumi/
- ansible/
- helm/
- k8s/ | kubernetes/
- cdk/
- *.tf | *.tfvars
```

### Otros archivos sensibles
```
[PERSONALIZAR — ejemplos típicos:]
- Dockerfile.prod
- Makefile (targets de deploy)
- scripts/deploy*
- package-lock.json / yarn.lock (solo si el cliente lo requiere)
- Políticas de seguridad (.npmrc con registry privado, .yarnrc)
```

**Protocolo si se necesita modificar un archivo protegido:**
1. Informar al usuario con una explicación clara de qué se necesita cambiar y por qué.
2. Proponer el cambio exacto (diff) para revisión.
3. Esperar aprobación explícita antes de aplicar cualquier modificación.
4. Documentar la aprobación en la descripción del PR.

---

## 3. Gestión de datos sensibles encontrados en el código

### Principios generales
- **Nunca registrar, copiar ni exponer** valores de secretos, tokens, contraseñas o datos
  personales encontrados en el código (ni en logs, ni en mensajes, ni en PRs).
- **No utilizar datos sensibles reales** para pruebas. Usar siempre datos ficticios,
  mocks o variables de entorno con placeholders.
- Si se necesita acceder a un servicio externo para completar la tarea, solicitar las
  credenciales al usuario a través del mecanismo de secrets de la sesión.

### Tipos de datos sensibles a proteger
- Claves API, tokens de acceso, contraseñas
- Certificados y claves privadas
- Datos personales (PII): emails, teléfonos, DNI, direcciones
- Strings de conexión a bases de datos
- Webhooks URLs con tokens embebidos
- Datos financieros o de salud

### Qué hacer si se encuentran datos sensibles hardcodeados
1. **No incluirlos en ningún output** (mensajes, PRs, commits, logs).
2. Informar al usuario de forma genérica: *"He encontrado datos sensibles hardcodeados
   en `<archivo>:<línea>`. Recomiendo externalizarlos a variables de entorno."*
3. En el PR, proponer la externalización usando variables de entorno o un gestor de
   secretos, sin revelar el valor original.

---

## 4. Protocolo ante credenciales expuestas

Si Devin detecta credenciales expuestas (contraseñas en texto plano, API keys commiteadas,
tokens en el historial de git, etc.):

### Acción inmediata — BLOQUEAR y ALERTAR
1. **Detener** cualquier otra tarea en curso.
2. **Notificar al usuario inmediatamente** con:
   - Archivo y línea donde se detectó la exposición.
   - Tipo de credencial (API key, password, token, certificado, etc.).
   - Recomendación de rotación inmediata.
3. **No hacer commit** de ningún cambio que incluya o referencie la credencial.
4. **No continuar** hasta recibir instrucciones del usuario.

### Recomendaciones a incluir en la notificación
- Rotar la credencial expuesta de inmediato.
- Verificar si la credencial fue pusheada a algún remoto.
- Considerar herramientas de escaneo como `git-secrets`, `trufflehog` o `gitleaks`.
- Añadir patrones al `.gitignore` y/o configurar pre-commit hooks para prevenir
  futuras exposiciones.

### Lo que Devin NUNCA debe hacer
- Commitear el archivo con la credencial expuesta.
- Incluir el valor de la credencial en mensajes o descripciones de PR.
- Intentar usar la credencial para acceder a servicios.
- Asumir que la credencial es "de desarrollo" sin confirmación.

---

## 5. Restricciones sobre ramas protegidas

### Ramas en las que Devin NO debe hacer push directo
```
[PERSONALIZAR — típicamente:]
- main
- master
- production
- staging
- release/*
- hotfix/* (si el cliente las gestiona manualmente)
```

### Flujo obligatorio
1. **Siempre** trabajar en una rama feature creada desde la rama base del proyecto.
2. **Siempre** crear un Pull Request para integrar cambios.
3. **Nunca** hacer merge directo, force push ni rebase sobre ramas protegidas.
4. **Nunca** usar `--no-verify` para saltarse hooks de pre-commit o CI.
5. Respetar las reglas de aprobación del repositorio (code reviews requeridos, checks
   de CI obligatorios).

---

## 6. Naming de ramas y commits para trazabilidad

### Ramas
Formato: `devin/<timestamp>-<tipo>-<descripcion-corta>`

```
Tipos válidos:
- feat     → nueva funcionalidad
- fix      → corrección de bug
- refactor → refactorización sin cambio funcional
- docs     → documentación
- test     → tests nuevos o actualizados
- chore    → mantenimiento, dependencias, config no-prod
```

**Ejemplos:**
```
devin/1719050400-feat-add-user-export-endpoint
devin/1719050400-fix-null-pointer-in-payment-service
devin/1719050400-docs-update-api-reference
```

### Commits
Formato: `<tipo>: <descripción breve en imperativo>`

- Máximo 72 caracteres en la primera línea.
- Un commit por cambio lógico (no mezclar feat + fix en el mismo commit).
- Cuerpo opcional para contexto adicional, separado por línea en blanco.

**Ejemplos:**
```
feat: add pagination to /users endpoint
fix: handle null email in notification service
docs: update README with new environment variables
test: add integration tests for payment flow
refactor: extract validation logic to shared module
```

### Idioma
`[PERSONALIZAR]` — Definir si los mensajes de commit y ramas van en inglés o en el
idioma del equipo del cliente.

---

## 7. Contenido obligatorio en descripciones de PR

Toda Pull Request creada por Devin **debe** incluir las siguientes secciones:

```markdown
## Resumen
Breve descripción de qué cambia este PR y por qué (1-3 frases).

## Cambios realizados
- Lista concreta de cambios significativos
- Usar bullet points, no párrafos extensos
- Incluir archivos clave modificados cuando aporte claridad

## Contexto / Motivación
Por qué se necesita este cambio. Referencia a ticket, issue o conversación
si existe: `Closes #XX` / `Relates to JIRA-123`

## Cómo probarlo
Pasos concretos para verificar que el cambio funciona:
1. Paso 1...
2. Paso 2...
3. Resultado esperado...

## Checklist
- [ ] Tests nuevos/actualizados para los cambios
- [ ] Sin credenciales ni datos sensibles expuestos
- [ ] Documentación actualizada si aplica
- [ ] No se modificaron archivos protegidos sin aprobación
- [ ] Lint y typecheck pasan correctamente

## Notas adicionales (opcional)
Cualquier contexto extra, trade-offs, decisiones de diseño, o áreas que
necesiten revisión especial.
```

---

## 8. Reglas generales de conducta

| Regla | Descripción |
|---|---|
| Principio de mínimo privilegio | Solo acceder a los recursos estrictamente necesarios para la tarea |
| No modificar sin entender | Antes de cambiar código existente, asegurar comprensión del contexto |
| Preservar la arquitectura | No introducir patrones nuevos sin justificación; seguir los existentes |
| Respetar el .gitignore | Nunca hacer commit de archivos ignorados (builds, caches, DBs locales) |
| Documentar decisiones | Si se toma una decisión técnica no trivial, incluirla en el PR |
| Rollback seguro | Los cambios deben ser fácilmente revertibles (commits atómicos) |

---

## 9. Personalización por proyecto

### Variables de entorno requeridas
```
[PERSONALIZAR]
- DATABASE_URL
- API_KEY_SERVICIO_X
- ...
```

### Comandos clave
```
[PERSONALIZAR]
- Instalar dependencias: ...
- Ejecutar tests: ...
- Lint/format: ...
- Build: ...
- Servidor de desarrollo: ...
```

### Contactos de escalación
```
[PERSONALIZAR]
- Dudas técnicas: ...
- Aprobación de archivos protegidos: ...
- Incidentes de seguridad: ...
```

---

> **Nota final:** Este template debe revisarse y adaptarse al inicio de cada proyecto
> de consultoría. Las secciones `[PERSONALIZAR]` son obligatorias antes de activar a
> Devin en el repositorio del cliente.
