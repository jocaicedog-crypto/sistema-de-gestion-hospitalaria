-- Insertar datos de EPS
INSERT INTO eps (eps_id, nombre, telefono, direccion) VALUES
(1, 'EPS Salud Total', '5551234567', 'Calle 10 #20-30, Bogotá'),
(2, 'EPS Sanitas', '5559876543', 'Avenida 15 #45-60, Bogotá'),
(3, 'EPS Axa Colpatria', '5554445555', 'Carrera 5 #10-15, Bogotá');

-- Insertar datos de Especialidades
INSERT INTO especialidad (especialidad_id, nombre, descripcion) VALUES
(1, 'Medicina General', 'Atención médica general y diagnóstico'),
(2, 'Cardiología', 'Enfermedades del corazón y sistema circulatorio'),
(3, 'Pediatría', 'Atención médica de niños'),
(4, 'Cirugía General', 'Procedimientos quirúrgicos'),
(5, 'Traumatología', 'Lesiones óseas y musculares');

-- Insertar Pacientes
INSERT INTO pacientes (documento_tipo, documento_numero, nombres, apellidos, fecha_nacimiento, sexo, direccion, telefono, correo, eps_id) VALUES
('CC', '1010123456', 'Juan', 'García López', '1980-05-15', 'M', 'Calle 45 #20-10', '3001234567', 'juan.garcia@email.com', 1),
('CC', '1010234567', 'María', 'Rodríguez Pérez', '1985-08-22', 'F', 'Carrera 10 #30-45', '3002345678', 'maria.rodriguez@email.com', 2),
('CC', '1010345678', 'Carlos', 'Martínez González', '1975-03-10', 'M', 'Avenida 20 #15-20', '3003456789', 'carlos.martinez@email.com', 1),
('CC', '1010456789', 'Ana', 'López Silva', '1990-11-18', 'F', 'Calle 60 #5-30', '3004567890', 'ana.lopez@email.com', 3),
('CC', '1010567890', 'Roberto', 'Sánchez Díaz', '1982-07-25', 'M', 'Carrera 25 #40-50', '3005678901', 'roberto.sanchez@email.com', 2),
('CC', '1010678901', 'Sandra', 'Fernández Torres', '1988-09-12', 'F', 'Avenida 5 #25-35', '3006789012', 'sandra.fernandez@email.com', 1),
('CC', '1010789012', 'Diego', 'Gómez Ruiz', '1992-01-30', 'M', 'Calle 35 #10-40', '3007890123', 'diego.gomez@email.com', 2),
('CC', '1010890123', 'Luz', 'Vargas Moreno', '1987-06-08', 'F', 'Carrera 15 #50-60', '3008901234', 'luz.vargas@email.com', 3),
('CC', '1010901234', 'Fernando', 'Castro Vega', '1979-12-20', 'M', 'Avenida 30 #35-45', '3009012345', 'fernando.castro@email.com', 1),
('CC', '1011012345', 'Patricia', 'Reyes Flores', '1986-04-14', 'F', 'Calle 50 #20-25', '3010123456', 'patricia.reyes@email.com', 2);

-- Insertar Personal (Médicos y Enfermeras)
INSERT INTO personal (tipo_personal, nombres, apellidos, documento, telefono, correo, especialidad_id, activo) VALUES
('medico', 'Dr. Alfonso', 'Rivas Mendez', '1020345678', '3011234567', 'alfonso.rivas@hospital.com', 1, TRUE),
('medico', 'Dra. Constanza', 'Morales Aguilar', '1020456789', '3012345678', 'constanza.morales@hospital.com', 2, TRUE),
('medico', 'Dr. Felipe', 'Gutiérrez Ruiz', '1020567890', '3013456789', 'felipe.gutierrez@hospital.com', 3, TRUE),
('medico', 'Dra. Gloria', 'Hernández López', '1020678901', '3014567890', 'gloria.hernandez@hospital.com', 4, TRUE),
('medico', 'Dr. Javier', 'Romero Díaz', '1020789012', '3015678901', 'javier.romero@hospital.com', 5, TRUE),
('enfermera', 'Nurse Rosa', 'Acosta Valencia', '1021234567', '3016789012', 'rosa.acosta@hospital.com', NULL, TRUE),
('enfermera', 'Nurse Claudia', 'Duarte Silva', '1021345678', '3017890123', 'claudia.duarte@hospital.com', NULL, TRUE),
('enfermera', 'Nurse Marcela', 'Suárez Gómez', '1021456789', '3018901234', 'marcela.suarez@hospital.com', NULL, TRUE),
('admin', 'Admin System', 'Hospital', '1021567890', '3019012345', 'admin@hospital.com', NULL, TRUE);

-- Insertar Habitaciones
INSERT INTO habitacion (numero, piso, tipo, estado) VALUES
(101, 1, 'privada', 'disponible'),
(102, 1, 'privada', 'ocupada'),
(103, 1, 'semi-privada', 'disponible'),
(104, 1, 'semi-privada', 'disponible'),
(201, 2, 'privada', 'disponible'),
(202, 2, 'privada', 'ocupada'),
(203, 2, 'semi-privada', 'disponible'),
(301, 3, 'uc', 'disponible'),
(302, 3, 'uc', 'ocupada');

-- Insertar Camas
INSERT INTO cama (habitacion_id, numero_cama, estado) VALUES
(1, 'A', 'disponible'),
(1, 'B', 'disponible'),
(2, 'A', 'ocupada'),
(3, 'A', 'disponible'),
(4, 'A', 'disponible'),
(5, 'A', 'disponible'),
(6, 'A', 'ocupada'),
(7, 'A', 'disponible'),
(8, 'A', 'disponible'),
(9, 'A', 'ocupada'),
(9, 'B', 'disponible');

-- Insertar Medicamentos
INSERT INTO medicamento (nombre, principio_activo, presentacion, precio_unitario) VALUES
('Paracetamol', 'Paracetamol 500mg', 'Tableta', 1200),
('Amoxicilina', 'Amoxicilina 500mg', 'Cápsula', 2500),
('Ibuprofeno', 'Ibuprofeno 400mg', 'Tableta', 1500),
('Omeprazol', 'Omeprazol 20mg', 'Cápsula', 3000),
('Metformina', 'Metformina 500mg', 'Tableta', 2000),
('Losartán', 'Losartán 50mg', 'Tableta', 4000),
('Atorvastatina', 'Atorvastatina 20mg', 'Tableta', 5000),
('Suero Fisiológico', 'Cloruro de Sodio 0.9%', 'Bolsa 500ml', 15000);

-- Insertar Procedimientos
INSERT INTO procedimiento (nombre, descripcion, costo) VALUES
('Consulta General', 'Consulta médica general', 50000),
('Electrocardiograma', 'ECG para evaluación cardíaca', 80000),
('Radiografía de Tórax', 'Radiografía del tórax', 60000),
('Análisis de Sangre', 'Análisis de laboratorio completo', 100000),
('Sutura de Herida', 'Sutura quirúrgica de herida', 40000),
('Inyección Intramuscular', 'Aplicación de inyección IM', 15000),
('Drenaje de Líquido', 'Procedimiento de drenaje', 120000);

-- Insertar Inventario de Medicamentos
INSERT INTO inventario (med_id, lote, fecha_vencimiento, cantidad) VALUES
(1, 'LOTE001', '2025-12-31', 500),
(2, 'LOTE002', '2025-11-30', 300),
(3, 'LOTE003', '2026-01-31', 400),
(4, 'LOTE004', '2025-10-31', 200),
(5, 'LOTE005', '2026-02-28', 350),
(6, 'LOTE006', '2025-09-30', 150),
(7, 'LOTE007', '2026-03-31', 250),
(8, 'LOTE008', '2025-08-31', 600);
