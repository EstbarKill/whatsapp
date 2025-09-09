"use client"

import { useMemo } from "react"
import type { Call } from "@/types/call"
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Phone, Clock, ArrowUpRight, Edit, Trash2, Calendar } from "lucide-react"
import { format } from "date-fns"
import { es } from "date-fns/locale"

interface CallListProps {
  calls: Call[]
  onEdit: (call: Call) => void
  onDelete: (id: string) => void
}

// Función para agrupar llamadas por mes
function groupCallsByMonth(calls: Call[]) {
  const grouped: Record<string, Call[]> = {}

  calls.forEach((call) => {
    const date = new Date(call.date)
    const monthKey = format(date, "yyyy-MM")
    const monthName = format(date, "MMMM yyyy", { locale: es })

    if (!grouped[monthKey]) {
      grouped[monthKey] = []
    }

    grouped[monthKey].push(call)
  })

  // Convertir a array y ordenar por mes (más reciente primero)
  return Object.entries(grouped)
    .map(([key, calls]) => ({
      monthKey: key,
      monthName: format(new Date(calls[0].date), "MMMM yyyy", { locale: es }),
      calls,
    }))
    .sort((a, b) => b.monthKey.localeCompare(a.monthKey))
}

export function CallList({ calls, onEdit, onDelete }: CallListProps) {
  // Agrupar llamadas por mes
  const groupedCalls = useMemo(() => groupCallsByMonth(calls), [calls])

  return (
    <div className="p-4">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-800">Registro de llamadas</h1>
      </div>

      {calls.length === 0 ? (
        <div className="text-center py-10 text-gray-500">No hay llamadas registradas</div>
      ) : (
        <div className="space-y-6">
          {groupedCalls.map((group) => (
            <div key={group.monthKey}>
              <div className="flex items-center mb-2">
                <Calendar className="h-5 w-5 mr-2 text-blue-600" />
                <h2 className="text-lg font-medium text-gray-700 capitalize">{group.monthName}</h2>
              </div>

              <div className="space-y-3">
                {group.calls.map((call) => (
                  <Card key={call.id} className="overflow-hidden">
                    <CardContent className="p-0">
                      <div className="flex items-center p-4">
                        <div className="h-10 w-10 rounded-full bg-blue-100 flex items-center justify-center mr-4">
                          <Phone className="h-5 w-5 text-blue-600" />
                        </div>
                        <div className="flex-1">
                          <div className="font-medium">
                            {call.useContactName && call.contactName ? call.contactName : call.toNumber}
                          </div>
                          <div className="text-sm text-gray-500 flex items-center">
                            <ArrowUpRight className="h-3 w-3 mr-1" />
                            Desde: {call.fromNumber}
                          </div>
                          <div className="text-xs text-gray-400">
                            {format(new Date(call.date), "d 'de' MMMM, yyyy", { locale: es })}
                          </div>
                        </div>
                        <div className="text-right">
                          <div className="text-sm text-gray-500">{call.startTime}</div>
                          <div className="text-xs flex items-center justify-end text-gray-400">
                            <Clock className="h-3 w-3 mr-1" />
                            {call.duration}
                          </div>
                        </div>
                      </div>
                      <div className="flex border-t border-gray-100">
                        <Button
                          variant="ghost"
                          className="flex-1 rounded-none py-2 h-10 text-blue-600"
                          onClick={() => onEdit(call)}
                        >
                          <Edit className="h-4 w-4 mr-2" />
                          Editar
                        </Button>
                        <div className="w-px bg-gray-100" />
                        <Button
                          variant="ghost"
                          className="flex-1 rounded-none py-2 h-10 text-red-600"
                          onClick={() => onDelete(call.id)}
                        >
                          <Trash2 className="h-4 w-4 mr-2" />
                          Eliminar
                        </Button>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
