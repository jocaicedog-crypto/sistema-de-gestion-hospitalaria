"use client"

import type React from "react"
import { useState, useEffect } from "react"

interface Patient {
  paciente_id: number
  documento_tipo: string
  documento_numero: string
  nombres: string
  apellidos: string
  fecha_nacimiento: string
  sexo: string
  direccion: string
  telefono: string
  correo: string
  eps_id: number
}

interface PatientFormModalProps {
  patient: Patient | null
  onSave: (data: Omit<Patient, "paciente_id">) => void
  onClose: () => void
}

export default function PatientFormModal({ patient, onSave, onClose }: PatientFormModalProps) {
  const [formData, setFormData] = useState({
    documento_tipo: "CC",
    documento_numero: "",
    nombres: "",
    apellidos: "",
    fecha_nacimiento: "",
    sexo: "M",
    direccion: "",
    telefono: "",
    correo: "",
    eps_id: 1,
  })

  useEffect(() => {
    if (patient) {
      setFormData({
        documento_tipo: patient.documento_tipo,
        documento_numero: patient.documento_numero,
        nombres: patient.nombres,
        apellidos: patient.apellidos,
        fecha_nacimiento: patient.fecha_nacimiento,
        sexo: patient.sexo,
        direccion: patient.direccion,
        telefono: patient.telefono,
        correo: patient.correo,
        eps_id: patient.eps_id,
      })
    }
  }, [patient])

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target
    setFormData((prev) => ({ ...prev, [name]: value }))
  }

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    onSave(formData)
  }

  return (
    <div className="fixed inset-0 bg-black/40 backdrop-blur-sm flex items-center justify-center p-4 z-50 animate-in fade-in duration-200">
      <div className="bg-white rounded-2xl shadow-2xl w-full max-w-2xl max-h-[90vh] overflow-y-auto border border-slate-200 animate-in zoom-in-95 duration-200">
        {/* Header */}
        <div className="flex items-center justify-between p-6 border-b border-slate-200 sticky top-0 bg-gradient-to-r from-white to-blue-50/50">
          <div>
            <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-emerald-600 bg-clip-text text-transparent">
              {patient ? "Editar Paciente" : "Nuevo Paciente"}
            </h2>
            <p className="text-sm text-slate-600 mt-1 font-medium">
              {patient
                ? "Actualiza la información del paciente"
                : "Completa el formulario para registrar un nuevo paciente"}
            </p>
          </div>
          <button
            onClick={onClose}
            className="p-2 text-slate-400 hover:text-slate-600 hover:bg-slate-100 rounded-lg transition-all duration-200"
          >
            <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit} className="p-6 space-y-8">
          {/* Documento */}
          <div>
            <h3 className="text-sm font-bold text-slate-900 mb-4 flex items-center gap-2 uppercase tracking-wider">
              <div className="w-1 h-5 bg-gradient-to-b from-blue-600 to-blue-400 rounded-full"></div>
              <svg className="w-5 h-5 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"
                />
              </svg>
              Identificación
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Tipo de Documento</label>
                <select
                  name="documento_tipo"
                  value={formData.documento_tipo}
                  onChange={handleChange}
                  className="input-field font-medium"
                >
                  <option value="CC">Cédula de Ciudadanía</option>
                  <option value="TI">Tarjeta de Identidad</option>
                  <option value="CE">Cédula de Extranjería</option>
                  <option value="PA">Pasaporte</option>
                </select>
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Número de Documento</label>
                <input
                  type="text"
                  name="documento_numero"
                  value={formData.documento_numero}
                  onChange={handleChange}
                  className="input-field font-medium"
                  placeholder="1234567890"
                  required
                />
              </div>
            </div>
          </div>

          {/* Datos Personales */}
          <div>
            <h3 className="text-sm font-bold text-slate-900 mb-4 flex items-center gap-2 uppercase tracking-wider">
              <div className="w-1 h-5 bg-gradient-to-b from-emerald-600 to-emerald-400 rounded-full"></div>
              <svg className="w-5 h-5 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                />
              </svg>
              Datos Personales
            </h3>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Nombres</label>
                <input
                  type="text"
                  name="nombres"
                  value={formData.nombres}
                  onChange={handleChange}
                  className="input-field font-medium"
                  placeholder="Juan Carlos"
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Apellidos</label>
                <input
                  type="text"
                  name="apellidos"
                  value={formData.apellidos}
                  onChange={handleChange}
                  className="input-field font-medium"
                  placeholder="García López"
                  required
                />
              </div>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mt-4">
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Fecha de Nacimiento</label>
                <input
                  type="date"
                  name="fecha_nacimiento"
                  value={formData.fecha_nacimiento}
                  onChange={handleChange}
                  className="input-field font-medium"
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Sexo</label>
                <select name="sexo" value={formData.sexo} onChange={handleChange} className="input-field font-medium">
                  <option value="M">Masculino</option>
                  <option value="F">Femenino</option>
                  <option value="O">Otro</option>
                </select>
              </div>
            </div>
          </div>

          {/* Información de Contacto */}
          <div>
            <h3 className="text-sm font-bold text-slate-900 mb-4 flex items-center gap-2 uppercase tracking-wider">
              <div className="w-1 h-5 bg-gradient-to-b from-purple-600 to-purple-400 rounded-full"></div>
              <svg className="w-5 h-5 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"
                />
              </svg>
              Contacto
            </h3>
            <div>
              <label className="block text-sm font-semibold text-slate-700 mb-2">Dirección</label>
              <input
                type="text"
                name="direccion"
                value={formData.direccion}
                onChange={handleChange}
                className="input-field font-medium"
                placeholder="Calle 1 #2 - 3"
                required
              />
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mt-4">
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Teléfono</label>
                <input
                  type="tel"
                  name="telefono"
                  value={formData.telefono}
                  onChange={handleChange}
                  className="input-field font-medium"
                  placeholder="3001234567"
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-slate-700 mb-2">Correo</label>
                <input
                  type="email"
                  name="correo"
                  value={formData.correo}
                  onChange={handleChange}
                  className="input-field font-medium"
                  placeholder="correo@ejemplo.com"
                  required
                />
              </div>
            </div>
          </div>

          {/* EPS */}
          <div>
            <h3 className="text-sm font-bold text-slate-900 mb-4 flex items-center gap-2 uppercase tracking-wider">
              <div className="w-1 h-5 bg-gradient-to-b from-orange-600 to-orange-400 rounded-full"></div>
              <svg className="w-5 h-5 text-orange-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M9 12l2 2 4-4M7.835 4.697a3.42 3.42 0 001.946-.806 3.42 3.42 0 014.438 0 3.42 3.42 0 001.946.806 3.42 3.42 0 013.138 3.138 3.42 3.42 0 00.806 1.946 3.42 3.42 0 010 4.438 3.42 3.42 0 00-.806 1.946 3.42 3.42 0 01-3.138 3.138 3.42 3.42 0 00-1.946.806 3.42 3.42 0 01-4.438 0 3.42 3.42 0 00-1.946-.806 3.42 3.42 0 01-3.138-3.138 3.42 3.42 0 00-.806-1.946 3.42 3.42 0 010-4.438 3.42 3.42 0 00.806-1.946 3.42 3.42 0 013.138-3.138z"
                />
              </svg>
              Información de Salud
            </h3>
            <label className="block text-sm font-semibold text-slate-700 mb-2">EPS</label>
            <select name="eps_id" value={formData.eps_id} onChange={handleChange} className="input-field font-medium">
              <option value={1}>EPS Salud Total</option>
              <option value={2}>EPS Sanitas</option>
              <option value={3}>EPS Axa Colpatria</option>
            </select>
          </div>

          {/* Botones */}
          <div className="flex gap-3 justify-end pt-6 border-t border-slate-200">
            <button type="button" onClick={onClose} className="btn-secondary">
              Cancelar
            </button>
            <button type="submit" className="btn-primary">
              {patient ? "Actualizar" : "Crear"} Paciente
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
