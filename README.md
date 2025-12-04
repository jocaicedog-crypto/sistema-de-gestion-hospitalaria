# Sistema de Gestión Hospitalaria

Interfaz gráfica de desktop para gestión de pacientes y personal hospitalario.

## Características

- Login seguro de usuario
- Gestión completa de pacientes
- Gestión de personal médico y administrativo
- Interfaz colorida y moderna con tkinter
- Preparado para conectar a base de datos MySQL

## Instalación

1. Instala Python 3.8+
2. Instala las dependencias:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

3. Ejecuta la aplicación:
   \`\`\`bash
   python main.py
   \`\`\`

## Credenciales Demo

- Usuario: `admin`
- Contraseña: `admin123`

## Estructura del Proyecto

\`\`\`
hospital-app/
├── main.py
├── requirements.txt
├── README.md
├── screens/
│   ├── login.py
│   └── dashboard.py
└── forms/
    ├── patient_form.py
    └── personal_form.py
\`\`\`

## Próximos Pasos

- Conectar a base de datos MySQL
- Agregar más módulos (citas, medicamentos, etc.)
- Implementar búsqueda y filtros
