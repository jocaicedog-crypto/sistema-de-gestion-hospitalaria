import { type NextRequest, NextResponse } from "next/server"
import mysql from "mysql2/promise"

const pool = mysql.createPool({
  host: process.env.DB_HOST || "localhost",
  user: process.env.DB_USER || "root",
  password: process.env.DB_PASSWORD || "",
  database: process.env.DB_NAME || "sistema_de_gestion_hospitalaria",
  waitForConnections: true,
  connectionLimit: 10,
  queueLimit: 0,
})

export async function PUT(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const data = await request.json()
    const connection = await pool.getConnection()

    const query = `
      UPDATE pacientes 
      SET documento_tipo = ?, documento_numero = ?, nombres = ?, apellidos = ?, 
          fecha_nacimiento = ?, sexo = ?, direccion = ?, telefono = ?, correo = ?, eps_id = ?
      WHERE paciente_id = ?
    `

    await connection.query(query, [
      data.documento_tipo,
      data.documento_numero,
      data.nombres,
      data.apellidos,
      data.fecha_nacimiento,
      data.sexo,
      data.direccion,
      data.telefono,
      data.correo,
      data.eps_id,
      params.id,
    ])

    connection.release()
    return NextResponse.json({ success: true })
  } catch (error) {
    console.error("Database error:", error)
    return NextResponse.json({ error: "Error updating patient" }, { status: 500 })
  }
}

export async function DELETE(request: NextRequest, { params }: { params: { id: string } }) {
  try {
    const connection = await pool.getConnection()
    await connection.query("DELETE FROM pacientes WHERE paciente_id = ?", [params.id])
    connection.release()
    return NextResponse.json({ success: true })
  } catch (error) {
    console.error("Database error:", error)
    return NextResponse.json({ error: "Error deleting patient" }, { status: 500 })
  }
}
