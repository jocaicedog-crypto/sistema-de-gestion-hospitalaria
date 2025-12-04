-- Crear base de datos
CREATE DATABASE IF NOT EXISTS hospital_db;
USE hospital_db;

-- Tabla EPS
CREATE TABLE IF NOT EXISTS eps (
    eps_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    telefono VARCHAR(20),
    direccion VARCHAR(255)
);

-- Tabla Especialidad
CREATE TABLE IF NOT EXISTS especialidad (
    especialidad_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion TEXT
);

-- Tabla Pacientes
CREATE TABLE IF NOT EXISTS pacientes (
    paciente_id INT AUTO_INCREMENT PRIMARY KEY,
    documento_tipo VARCHAR(10) NOT NULL,
    documento_numero VARCHAR(20) NOT NULL UNIQUE,
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    fecha_nacimiento DATE,
    sexo VARCHAR(1),
    direccion VARCHAR(255),
    telefono VARCHAR(20),
    correo VARCHAR(100),
    eps_id INT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (eps_id) REFERENCES eps(eps_id)
);

-- Tabla Personal (Médicos, Enfermeras, Admins)
CREATE TABLE IF NOT EXISTS personal (
    personal_id INT AUTO_INCREMENT PRIMARY KEY,
    tipo_personal VARCHAR(50),
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    documento VARCHAR(20) UNIQUE,
    telefono VARCHAR(20),
    correo VARCHAR(100),
    especialidad_id INT,
    activo BOOLEAN DEFAULT TRUE,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (especialidad_id) REFERENCES especialidad(especialidad_id)
);

-- Tabla Habitaciones
CREATE TABLE IF NOT EXISTS habitacion (
    habitacion_id INT AUTO_INCREMENT PRIMARY KEY,
    numero INT NOT NULL,
    piso INT,
    tipo VARCHAR(50),
    estado VARCHAR(50),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla Camas
CREATE TABLE IF NOT EXISTS cama (
    cama_id INT AUTO_INCREMENT PRIMARY KEY,
    habitacion_id INT NOT NULL,
    numero_cama VARCHAR(10),
    estado VARCHAR(50),
    FOREIGN KEY (habitacion_id) REFERENCES habitacion(habitacion_id)
);

-- Tabla Medicamentos
CREATE TABLE IF NOT EXISTS medicamento (
    med_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    principio_activo VARCHAR(100),
    presentacion VARCHAR(50),
    precio_unitario DECIMAL(10, 2),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla Inventario
CREATE TABLE IF NOT EXISTS inventario (
    inventario_id INT AUTO_INCREMENT PRIMARY KEY,
    med_id INT NOT NULL,
    lote VARCHAR(50),
    fecha_vencimiento DATE,
    cantidad INT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (med_id) REFERENCES medicamento(med_id)
);

-- Tabla Procedimientos
CREATE TABLE IF NOT EXISTS procedimiento (
    procedimiento_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    costo DECIMAL(10, 2),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla Citas
CREATE TABLE IF NOT EXISTS cita (
    cita_id INT AUTO_INCREMENT PRIMARY KEY,
    paciente_id INT NOT NULL,
    personal_id INT,
    fecha_hora DATETIME,
    motivo TEXT,
    estado VARCHAR(50),
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (paciente_id) REFERENCES pacientes(paciente_id),
    FOREIGN KEY (personal_id) REFERENCES personal(personal_id)
);

-- Tabla Usuarios (para login)
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL UNIQUE,
    contraseña VARCHAR(255) NOT NULL,
    tipo VARCHAR(50),
    activo BOOLEAN DEFAULT TRUE,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Insertar usuario demo
INSERT INTO usuarios (nombre, contraseña, tipo) VALUES ('admin', 'admin123', 'admin');

-- Índices para mejor rendimiento
CREATE INDEX idx_paciente_documento ON pacientes(documento_numero);
CREATE INDEX idx_personal_documento ON personal(documento);
CREATE INDEX idx_cita_paciente ON cita(paciente_id);
CREATE INDEX idx_cita_personal ON cita(personal_id);
CREATE INDEX idx_inventario_medicamento ON inventario(med_id);
