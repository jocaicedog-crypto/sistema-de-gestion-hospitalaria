"use client"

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

interface PatientsTableProps {
  patients: Patient[]
  onEdit: (patient: Patient) => void
  onDelete: (id: number) => void
}

export default function PatientsTable({ patients, onEdit, onDelete }: PatientsTableProps) {
  if (patients.length === 0) {
    return (
      <div className="card-section text-center py-12">
        <svg className="w-16 h-16 text-gray-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={1.5}
            d="M12 20h9M16.5 3.5a2.121 2.121 0 013 3L7 19H4v-3L16.5 3.5z"
          />
        </svg>
        <p className="text-gray-500 font-medium">No hay pacientes registrados</p>
        <p className="text-gray-400 text-sm mt-1">Crea uno nuevo para comenzar</p>
      </div>
    )
  }

  return (
    <div className="card-base overflow-hidden">
      <div className="overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-slate-200 bg-gradient-to-r from-slate-50 to-blue-50">
              <th className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-widest">Nombre</th>
              <th className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-widest">
                Documento
              </th>
              <th className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-widest">
                Teléfono
              </th>
              <th className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-widest">Correo</th>
              <th className="px-6 py-4 text-left text-xs font-bold text-slate-700 uppercase tracking-widest">Sexo</th>
              <th className="px-6 py-4 text-center text-xs font-bold text-slate-700 uppercase tracking-widest">
                Acciones
              </th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-200">
            {patients.map((patient, index) => (
              <tr key={patient.paciente_id} className="hover:bg-blue-50/50 transition-all duration-200 group">
                <td className="px-6 py-4">
                  <div>
                    <p className="font-semibold text-slate-900 group-hover:text-blue-700 transition-colors">
                      {patient.nombres} {patient.apellidos}
                    </p>
                    <p className="text-xs text-slate-500 mt-0.5 font-medium">{patient.fecha_nacimiento}</p>
                  </div>
                </td>
                <td className="px-6 py-4 text-sm text-slate-700">
                  <span className="inline-flex items-center px-3 py-1.5 rounded-full text-xs font-bold bg-blue-100/80 text-blue-700 border border-blue-200/50">
                    {patient.documento_tipo} • {patient.documento_numero}
                  </span>
                </td>
                <td className="px-6 py-4 text-sm text-slate-700 font-medium">{patient.telefono}</td>
                <td className="px-6 py-4 text-sm text-slate-700 truncate font-medium">{patient.correo}</td>
                <td className="px-6 py-4">
                  <span
                    className={`inline-flex items-center justify-center px-3 py-1.5 rounded-full text-xs font-bold ${
                      patient.sexo === "M"
                        ? "bg-blue-100/80 text-blue-700 border border-blue-200/50"
                        : patient.sexo === "F"
                          ? "bg-pink-100/80 text-pink-700 border border-pink-200/50"
                          : "bg-purple-100/80 text-purple-700 border border-purple-200/50"
                    }`}
                  >
                    {patient.sexo === "M" ? "M" : patient.sexo === "F" ? "F" : "O"}
                  </span>
                </td>
                <td className="px-6 py-4">
                  <div className="flex gap-2 justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-200">
                    <button
                      onClick={() => onEdit(patient)}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-bold text-blue-600 hover:bg-blue-100 hover:text-blue-700 rounded-lg transition-all duration-200 border border-blue-200 hover:border-blue-300 active:scale-95"
                    >
                      <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          strokeWidth={2}
                          d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z"
                        />
                      </svg>
                      Editar
                    </button>
                    <button
                      onClick={() => onDelete(patient.paciente_id)}
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-bold text-red-600 hover:bg-red-100 hover:text-red-700 rounded-lg transition-all duration-200 border border-red-200 hover:border-red-300 active:scale-95"
                    >
                      <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path
                          strokeLinecap="round"
                          strokeLinejoin="round"
                          strokeWidth={2}
                          d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
                        />
                      </svg>
                      Eliminar
                    </button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}
