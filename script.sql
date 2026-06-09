CREATE DATABASE IF NOT EXISTS sistema_alumnos;
USE sistema_alumnos;

CREATE TABLE IF NOT EXISTS alumnos (
    matricula VARCHAR(10) PRIMARY KEY,
    apellido_paterno VARCHAR(50),
    apellido_materno VARCHAR(50),
    nombre VARCHAR(50),
    curp VARCHAR(18),
    especialidad VARCHAR(50),
    telefono VARCHAR(10),
    ciudad VARCHAR(50),
    estado VARCHAR(50),
    foto_ruta VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(50) UNIQUE,
    password VARCHAR(255)
);
-- Nota: Asegúrate de insertar un usuario con contraseña hasheada (bcrypt)

CREATE TABLE IF NOT EXISTS tareas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    materia VARCHAR(50),
    descripcion VARCHAR(255),
    fecha_entrega DATE,
    estado VARCHAR(20) DEFAULT 'Pendiente'
);

DROP DATABASE IF EXISTS sistema_alumnos;
CREATE DATABASE sistema_alumnos;
USE sistema_alumnos;

CREATE TABLE alumnos (
    matricula VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(50),
    apellido_paterno VARCHAR(50),
    apellido_materno VARCHAR(50),
    curp VARCHAR(18),
    especialidad VARCHAR(50),
    telefono VARCHAR(10),
    ciudad VARCHAR(50),
    estado VARCHAR(50),
    foto_ruta VARCHAR(255)
);

CREATE TABLE tareas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    materia VARCHAR(50),
    descripcion VARCHAR(255),
    estado VARCHAR(20) DEFAULT 'Pendiente'
);