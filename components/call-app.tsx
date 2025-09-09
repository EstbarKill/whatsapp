"use client"

import { useState } from "react"
import { CallList } from "@/components/call-list"
import { CallToolsPanel } from "@/components/call-tools-panel"
import type { Call } from "@/types/call"

export function CallApp() {
  // Actualizar el estado inicial de las llamadas para incluir los nuevos campos
  const [calls, setCalls] = useState<Call[]>([
    {
      id: "1",
      startTime: "10:30",
      duration: "5:23",
      toNumber: "+1 555-123-4567",
      fromNumber: "+1 555-987-6543",
      contactName: "Juan Pérez",
      useContactName: true,
      date: "2023-06-15",
    },
    {
      id: "2",
      startTime: "14:15",
      duration: "2:45",
      toNumber: "+1 555-222-3333",
      fromNumber: "+1 555-987-6543",
      contactName: "",
      useContactName: false,
      date: "2023-06-20",
    },
    {
      id: "3",
      startTime: "16:05",
      duration: "0:45",
      toNumber: "+1 555-444-5555",
      fromNumber: "+1 555-987-6543",
      contactName: "María González",
      useContactName: true,
      date: "2023-07-05",
    },
  ])

  const [editingCall, setEditingCall] = useState<Call | null>(null)

  const addCall = (call: Omit<Call, "id">) => {
    const newCall = {
      ...call,
      id: Date.now().toString(),
    }
    setCalls([...calls, newCall])
  }

  const updateCall = (updatedCall: Call) => {
    setCalls(calls.map((call) => (call.id === updatedCall.id ? updatedCall : call)))
    setEditingCall(null)
  }

  const deleteCall = (id: string) => {
    setCalls(calls.filter((call) => call.id !== id))
  }

  return (
    <div className="flex flex-col md:flex-row h-screen">
      <div className="flex-1 overflow-y-auto">
        <CallList calls={calls} onEdit={setEditingCall} onDelete={deleteCall} />
      </div>
      <div className="w-full md:w-96 border-l border-gray-200 bg-white">
        <CallToolsPanel
          onAddCall={addCall}
          editingCall={editingCall}
          onUpdateCall={updateCall}
          onCancelEdit={() => setEditingCall(null)}
        />
      </div>
    </div>
  )
}
