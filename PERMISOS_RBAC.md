# Sistema de Gestión Hospitalaria - Control de Acceso por Roles (RBAC)

## 📋 Resumen de Roles y Permisos

### 👤 **PACIENTE** (`paciente`)
**Descripción**: Usuario central que gestiona activamente su propia información, citas y salud.

**Puede hacer:**
- ✅ Agendar citas médicas
- ✅ Ver su historial médico (atenciones, procedimientos realizados)
- ✅ Ver su plan de tratamiento (prescripciones, diagnósticos)
- ✅ Visualizar medicamentos disponibles
- ✅ Ver sus facturas (creadas por enfermero)
- ✅ Registrar pagos de facturas
- ✅ Ver historial de pagos realizados

**NO puede hacer:**
- ❌ Crear facturas (solo enfermero/admin)
- ❌ Crear otros pacientes
- ❌ Crear personal médico
- ❌ Crear medicamentos
- ❌ Registrar atenciones médicas
- ❌ Prescribir medicamentos
- ❌ Registrar procedimientos

**Tarjetas visibles en dashboard:**
1. VER MEDICAMENTOS
2. CITAS
3. VER ATENCIONES
4. VER PRESCRIPCIONES
5. VER DIAGNOSTICOS
6. VER PROCEDIMIENTOS
7. VER FACTURAS
8. VER PAGOS
9. PAGOS (Registrar)

---

### 👨‍⚕️ **MÉDICO** (`medico`)
**Descripción**: Personal de salud responsable del diagnóstico y tratamiento de pacientes.

**Puede hacer:**
- ✅ Registrar nuevos pacientes
- ✅ Agendar citas médicas
- ✅ Registrar atenciones médicas
- ✅ Prescribir medicamentos
- ✅ Registrar procedimientos
- ✅ Ver historial médico de pacientes
- ✅ Ver lista de personal
- ✅ Ver agenda del personal

**NO puede hacer:**
- ❌ Crear personal médico
- ❌ Crear/editar medicamentos
- ❌ Crear facturas
- ❌ Registrar pagos

**Tarjetas visibles en dashboard:**
1. VER MEDICAMENTOS
2. CITAS
3. VER ATENCIONES
4. VER PRESCRIPCIONES
5. VER DIAGNOSTICOS
6. VER PROCEDIMIENTOS
7. VER FACTURAS
8. VER PAGOS
9. VER PACIENTES
10. PACIENTES (Crear)
11. VER PERSONAL
12. AGENDA PERSONAL
13. ATENCIONES (Registrar)
14. PRESCRIPCIONES (Crear)
15. PROCEDIMIENTOS (Registrar)

---

### 👩‍⚕️ **ENFERMERO** (`enfermero`)
**Descripción**: Personal de salud que asiste en procedimientos, gestiona medicamentos y facturación.

**Puede hacer:**
- ✅ Agendar citas médicas
- ✅ Registrar atenciones médicas (suministros, observaciones)
- ✅ Prescribir medicamentos
- ✅ Registrar procedimientos
- ✅ Crear/editar medicamentos
- ✅ Generar y gestionar facturas
- ✅ Registrar pagos
- ✅ Ver historial médico de pacientes
- ✅ Ver lista de personal
- ✅ Ver agenda del personal

**NO puede hacer:**
- ❌ Crear pacientes
- ❌ Crear personal médico
- ❌ Crear diagnósticos (solo médicos)

**Tarjetas visibles en dashboard:**
1. VER MEDICAMENTOS
2. CITAS
3. VER ATENCIONES
4. VER PRESCRIPCIONES
5. VER DIAGNOSTICOS
6. VER PROCEDIMIENTOS
7. VER FACTURAS
8. VER PAGOS
9. VER PACIENTES
10. VER PERSONAL
11. AGENDA PERSONAL
12. MEDICAMENTOS (Crear/Editar)
13. ATENCIONES (Registrar)
14. PRESCRIPCIONES (Crear)
15. PROCEDIMIENTOS (Registrar)
16. FACTURAS (Crear)
17. PAGOS (Registrar)

---

### 🔐 **ADMIN** (`admin`)
**Descripción**: Administrador del sistema con acceso total.

**Puede hacer:**
- ✅ **ACCESO TOTAL**: Crear, editar, eliminar pacientes, personal, medicamentos, citas, atenciones, prescripciones, diagnósticos, procedimientos, facturas, pagos
- ✅ Gestionar usuarios y roles
- ✅ Ver todas las listas y reportes

**NO puede hacer:**
- ❌ Nada (acceso completo)

**Tarjetas visibles en dashboard:**
- Todas las tarjetas disponibles

---

## 🧪 Usuarios de Prueba

| Usuario | Username | Contraseña | Rol |
|---------|----------|-----------|-----|
| Ricardo | ricardo | 12345 | admin |
| Dr. Juan Perez | dr_juan | 12345 | medico |
| Enf. Maria Lopez | enf_maria | 12345 | enfermero |
| Nicolas | nicolas | 123456 | paciente |
| Luis | luis | 123567 | paciente |

---

## 🧪 Pruebas Sugeridas

### Test 1: Paciente
1. Inicia sesión: `nicolas` / `123456`
2. Verifica que veas solo las 8 tarjetas de paciente
3. Intenta agendar una cita (debe permitir)
4. Intenta crear un paciente (debe mostrar "Acceso denegado")
5. Intenta crear un medicamento (debe mostrar "Acceso denegado")

### Test 2: Médico
1. Inicia sesión: `dr_juan` / `12345`
2. Verifica que veas las tarjetas médicas + gestión
3. Intenta registrar una atención (debe permitir)
4. Intenta crear medicamento (debe mostrar "Acceso denegado")
5. Intenta crear personal (debe mostrar "Acceso denegado")

### Test 3: Enfermero
1. Inicia sesión: `enf_maria` / `12345`
2. Verifica que veas todas las tarjetas médicas + facturación
3. Intenta crear medicamento (debe permitir)
4. Intenta registrar factura (debe permitir)
5. Intenta crear personal (debe mostrar "Acceso denegado")

### Test 4: Admin
1. Inicia sesión: `ricardo` / `12345`
2. Verifica que veas TODAS las tarjetas
3. Intenta todas las acciones (todas deben permitir)

---

## 🔄 Cómo Cambiar Roles de Usuarios

Ejecuta este SQL en tu cliente MySQL (phpMyAdmin, HeidiSQL):

```sql
-- Cambiar rol de un usuario
UPDATE usuarios SET rol = 'admin' WHERE username = 'nombre_usuario';
UPDATE usuarios SET rol = 'medico' WHERE username = 'nombre_usuario';
UPDATE usuarios SET rol = 'enfermero' WHERE username = 'nombre_usuario';
UPDATE usuarios SET rol = 'paciente' WHERE username = 'nombre_usuario';

-- Ver todos los usuarios y sus roles
SELECT id, nombre, username, rol FROM usuarios;
```

---

## 📝 Restricciones Técnicas Implementadas

### Formularios Protegidos:
- `patient_form.py`: Solo admin, médico
- `personal_form.py`: Solo admin
- `cita_form.py`: Todos (incluyendo paciente)
- `atencion_form.py`: Admin, médico, enfermero
- `prescripcion_form.py`: Admin, médico, enfermero
- `procedimiento_form.py`: Admin, médico, enfermero
- `medicamento_form.py`: Admin, médico, enfermero
- `factura_form.py`: Admin, enfermero, paciente
- `pago_form.py`: Admin, enfermero, paciente

### Listas (Lectura):
- Todos pueden ver listas que su rol permite

### Dashboard:
- Dinámico: solo muestra tarjetas permitidas por rol
- Header muestra: "Usuario: {nombre} ({rol})"

---

## 🔐 Seguridad

- Sesión mantiene el rol del usuario autenticado
- Cada función clave verifica `has_role()` antes de ejecutar
- Al logout, se limpia la sesión
- Mensajes de error informan sobre restricciones de acceso

---

Generado: Diciembre 3, 2025
Sistema: Hospital Management GUI v2.0
