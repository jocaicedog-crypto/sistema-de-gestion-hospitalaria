"use client"

import { useState } from "react"
import LoginPage from "@/components/auth/login-page"
import DashboardPage from "@/components/dashboard/dashboard-page"

export default function Home() {
  const [isAuthenticated, setIsAuthenticated] = useState(false)

  if (!isAuthenticated) {
    return <LoginPage onLogin={() => setIsAuthenticated(true)} />
  }

  return <DashboardPage onLogout={() => setIsAuthenticated(false)} />
}
