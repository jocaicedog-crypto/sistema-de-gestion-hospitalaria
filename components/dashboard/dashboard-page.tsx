"use client"

import { useState } from "react"
import PatientsTable from "@/components/patients/patients-table"
import PatientFormModal from "@/components/patients/patient-form-modal"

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

interface DashboardPageProps {
  onLogout: () => void
}

export default function DashboardPage({ onLogout }: DashboardPageProps) {
  const [patients, setPatients] = useState<Patient[]>([
    {
      paciente_id: 1,
      documento_tipo: "CC",
      documento_numero: "1234567890",
      nombres: "Juan Carlos",
      apellidos: "García López",
      fecha_nacimiento: "1980-05-15",
      sexo: "M",
      direccion: "Calle 1 #2-3",
      telefono: "3001234567",
      correo: "juan.garcia@email.com",
      eps_id: 1,
    },
    {
      paciente_id: 2,
      documento_tipo: "CC",
      documento_numero: "9876543210",
      nombres: "María",
      apellidos: "Rodríguez Martínez",
      fecha_nacimiento: "1990-08-22",
      sexo: "F",
      direccion: "Carrera 5 #6-7",
      telefono: "3109876543",
      correo: "maria.rodriguez@email.com",
      eps_id: 2,
    },
    {
      paciente_id: 3,
      documento_tipo: "CC",
      documento_numero: "5555555555",
      nombres: "Pedro",
      apellidos: "Sánchez Díaz",
      fecha_nacimiento: "1985-03-10",
      sexo: "M",
      direccion: "Avenida Principal #10-15",
      telefono: "3201111111",
      correo: "pedro.sanchez@email.com",
      eps_id: 1,
    },
    {
      paciente_id: 4,
      documento_tipo: "CC",
      documento_numero: "7777777777",
      nombres: "Laura",
      apellidos: "Fernández González",
      fecha_nacimiento: "1995-12-03",
      sexo: "F",
      direccion: "Calle 20 #15-30",
      telefono: "3152222222",
      correo: "laura.fernandez@email.com",
      eps_id: 3,
    },
    {
      paciente_id: 5,
      documento_tipo: "CC",
      documento_numero: "3333333333",
      nombres: "Carlos",
      apellidos: "Moreno Ruiz",
      fecha_nacimiento: "1988-07-18",
      sexo: "M",
      direccion: "Diagonal 10 #5-20",
      telefono: "3183333333",
      correo: "carlos.moreno@email.com",
      eps_id: 2,
    },
  ])

  const [showModal, setShowModal] = useState(false)
  const [editingPatient, setEditingPatient] = useState<Patient | null>(null)
  const [searchTerm, setSearchTerm] = useState("")

  const handleAddPatient = () => {
    setEditingPatient(null)
    setShowModal(true)
  }

  const handleEditPatient = (patient: Patient) => {
    setEditingPatient(patient)
    setShowModal(true)
  }

  const handleDeletePatient = (id: number) => {
    if (confirm("¿Está seguro que desea eliminar este paciente?")) {
      setPatients(patients.filter((p) => p.paciente_id !== id))
    }
  }

  const handleSavePatient = (data: Omit<Patient, "paciente_id">) => {
    if (editingPatient) {
      setPatients(patients.map((p) => (p.paciente_id === editingPatient.paciente_id ? { ...p, ...data } : p)))
    } else {
      const newPatient: Patient = {
        ...data,
        paciente_id: Math.max(...patients.map((p) => p.paciente_id), 0) + 1,
      }
      setPatients([...patients, newPatient])
    }
    setShowModal(false)
  }

  const filteredPatients = patients.filter(
    (p) =>
      p.nombres.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.apellidos.toLowerCase().includes(searchTerm.toLowerCase()) ||
      p.documento_numero.includes(searchTerm),
  )

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 to-blue-50">
      <header className="bg-white border-b border-slate-200 shadow-sm sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-5">
          <div className="flex justify-between items-center">
            <div>
              <div className="flex items-center gap-3">
                <div className="inline-flex items-center justify-center w-11 h-11 bg-gradient-to-br from-blue-600 to-emerald-500 rounded-xl shadow-lg">
                  <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M12 18h.01M8 21h8a2 2 0 002-2V5a2 2 0 00-2-2H8a2 2 0 00-2 2v14a2 2 0 002 2z"
                    />
                  </svg>
                </div>
                <div>
                  <h1 className="text-2xl font-bold text-gray-900">HospitalCare</h1>
                  <p className="text-xs text-gray-500 font-medium">Gestión de Pacientes</p>
                </div>
              </div>
            </div>
            <button
              onClick={onLogout}
              className="inline-flex items-center gap-2 px-4 py-2 text-sm font-medium text-gray-700 hover:bg-red-50 hover:text-red-600 rounded-lg transition-all duration-200 border border-transparent hover:border-red-200"
            >
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  strokeWidth={2}
                  d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"
                />
              </svg>
              Cerrar sesión
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-5 mb-8">
          <div className="card-base bg-gradient-to-br from-blue-50 to-blue-100/50 border-blue-200 overflow-hidden group">
            <div className="absolute top-0 right-0 w-20 h-20 bg-blue-200/30 rounded-bl-3xl group-hover:scale-110 transition-transform duration-300"></div>
            <div className="flex items-center justify-between relative z-10">
              <div>
                <p className="text-blue-600 text-sm font-semibold uppercase tracking-wider">Total de Pacientes</p>
                <p className="text-4xl font-bold text-blue-900 mt-2">{patients.length}</p>
              </div>
              <div className="inline-flex items-center justify-center w-14 h-14 bg-blue-500/10 rounded-xl">
                <svg className="w-7 h-7 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={1.5}
                    d="M12 4.354a4 4 0 110 5.292M15 21H3.914a3 3 0 01-2.857-4.354M9 21h6"
                  />
                </svg>
              </div>
            </div>
          </div>

          <div className="card-base bg-gradient-to-br from-emerald-50 to-emerald-100/50 border-emerald-200 overflow-hidden group">
            <div className="absolute top-0 right-0 w-20 h-20 bg-emerald-200/30 rounded-bl-3xl group-hover:scale-110 transition-transform duration-300"></div>
            <div className="flex items-center justify-between relative z-10">
              <div>
                <p className="text-emerald-600 text-sm font-semibold uppercase tracking-wider">Pacientes Activos</p>
                <p className="text-4xl font-bold text-emerald-900 mt-2">{patients.length}</p>
              </div>
              <div className="inline-flex items-center justify-center w-14 h-14 bg-emerald-500/10 rounded-xl">
                <svg className="w-7 h-7 text-emerald-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={1.5}
                    d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"
                  />
                </svg>
              </div>
            </div>
          </div>

          <div className="card-base bg-gradient-to-br from-purple-50 to-purple-100/50 border-purple-200 overflow-hidden group">
            <div className="absolute top-0 right-0 w-20 h-20 bg-purple-200/30 rounded-bl-3xl group-hover:scale-110 transition-transform duration-300"></div>
            <div className="flex items-center justify-between relative z-10">
              <div>
                <p className="text-purple-600 text-sm font-semibold uppercase tracking-wider">Registros Hoy</p>
                <p className="text-4xl font-bold text-purple-900 mt-2">3</p>
              </div>
              <div className="inline-flex items-center justify-center w-14 h-14 bg-purple-500/10 rounded-xl">
                <svg className="w-7 h-7 text-purple-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={1.5}
                    d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"
                  />
                </svg>
              </div>
            </div>
          </div>
        </div>

        {/* Search and Add Button */}
        <div className="flex flex-col sm:flex-row gap-4 mb-6">
          <div className="flex-1 relative">
            <svg
              className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400"
              fill="none"
              stroke="currentColor"
              viewBox="0 0 24 24"
            >
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"
              />
            </svg>
            <input
              type="text"
              placeholder="Buscar paciente por nombre, documento..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="input-field pl-10 w-full"
            />
          </div>
          <button onClick={handleAddPatient} className="btn-primary whitespace-nowrap flex items-center gap-2 px-6">
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
            </svg>
            Nuevo Paciente
          </button>
        </div>

        {/* Patients Table */}
        {filteredPatients.length === 0 ? (
          <div className="card-base text-center py-12">
            <svg className="w-16 h-16 text-gray-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={1.5}
                d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2.586a1 1 0 00-.707.293l-2.414 2.414a1 1 0 01-.707.293h-3.172a1 1 0 01-.707-.293l-2.414-2.414A1 1 0 006.586 13H4"
              />
            </svg>
            <p className="text-gray-500 font-medium">No hay pacientes que coincidan con la búsqueda</p>
            <p className="text-gray-400 text-sm mt-1">Intenta con otro término de búsqueda</p>
          </div>
        ) : (
          <PatientsTable patients={filteredPatients} onEdit={handleEditPatient} onDelete={handleDeletePatient} />
        )}
      </main>

      {/* Modal */}
      {showModal && (
        <PatientFormModal patient={editingPatient} onSave={handleSavePatient} onClose={() => setShowModal(false)} />
      )}
    </div>
  )
}
