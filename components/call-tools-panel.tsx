"use client"

import type React from "react"

import { useState, useEffect } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Switch } from "@/components/ui/switch"
import { Calendar } from "@/components/ui/calendar"
import { Popover, PopoverContent, PopoverTrigger } from "@/components/ui/popover"
import { format } from "date-fns"
import { es } from "date-fns/locale"
import { CalendarIcon, PhoneCall, Save, X } from "lucide-react"
import type { Call } from "@/types/call"

interface CallToolsPanelProps {
  onAddCall: (call: Omit<Call, "id">) => void
  editingCall: Call | null
  onUpdateCall: (call: Call) => void
  onCancelEdit: () => void
}

export function CallToolsPanel({ onAddCall, editingCall, onUpdateCall, onCancelEdit }: CallToolsPanelProps) {
  const [startTime, setStartTime] = useState("")
  const [duration, setDuration] = useState("")
  const [toNumber, setToNumber] = useState("")
  const [fromNumber, setFromNumber] = useState("")
  const [contactName, setContactName] = useState("")
  const [useContactName, setUseContactName] = useState(false)
  const [date, setDate] = useState<Date>(new Date())

  useEffect(() => {
    if (editingCall) {
      setStartTime(editingCall.startTime)
      setDuration(editingCall.duration)
      setToNumber(editingCall.toNumber)
      setFromNumber(editingCall.fromNumber)
      setContactName(editingCall.contactName || "")
      setUseContactName(editingCall.useContactName)
      setDate(editingCall.date ? new Date(editingCall.date) : new Date())
    } else {
      resetForm()
    }
  }, [editingCall])

  const resetForm = () => {
    setStartTime("")
    setDuration("")
    setToNumber("")
    setFromNumber("")
    setContactName("")
    setUseContactName(false)
    setDate(new Date())
  }

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()

    const callData = {
      startTime,
      duration,
      toNumber,
      fromNumber,
      contactName,
      useContactName,
      date: format(date, "yyyy-MM-dd"),
    }

    if (editingCall) {
      onUpdateCall({
        id: editingCall.id,
        ...callData,
      })
    } else {
      onAddCall(callData)
      resetForm()
    }
  }

  return (
    <div className="p-4">
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-xl font-bold text-gray-800">{editingCall ? "Editar llamada" : "Agregar llamada"}</h2>
        {editingCall && (
          <Button variant="ghost" size="icon" onClick={onCancelEdit}>
            <X className="h-5 w-5" />
          </Button>
        )}
      </div>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div className="space-y-2">
          <Label htmlFor="date">Fecha de la llamada</Label>
          <Popover>
            <PopoverTrigger asChild>
              <Button variant="outline" className="w-full justify-start text-left font-normal">
                <CalendarIcon className="mr-2 h-4 w-4" />
                {date ? format(date, "PPP", { locale: es }) : "Seleccionar fecha"}
              </Button>
            </PopoverTrigger>
            <PopoverContent className="w-auto p-0">
              <Calendar mode="single" selected={date} onSelect={(date) => date && setDate(date)} initialFocus />
            </PopoverContent>
          </Popover>
        </div>

        <div className="space-y-2">
          <Label htmlFor="startTime">Hora de inicio</Label>
          <Input
            id="startTime"
            placeholder="Ej: 14:30"
            value={startTime}
            onChange={(e) => setStartTime(e.target.value)}
            required
          />
        </div>

        <div className="space-y-2">
          <Label htmlFor="duration">Duración (minutos:segundos)</Label>
          <Input
            id="duration"
            placeholder="Ej: 5:23"
            value={duration}
            onChange={(e) => setDuration(e.target.value)}
            required
          />
        </div>

        <div className="space-y-2">
          <div className="flex items-center justify-between">
            <Label htmlFor="useContactName">Usar nombre de contacto</Label>
            <Switch id="useContactName" checked={useContactName} onCheckedChange={setUseContactName} />
          </div>
        </div>

        {useContactName ? (
          <div className="space-y-2">
            <Label htmlFor="contactName">Nombre del contacto</Label>
            <Input
              id="contactName"
              placeholder="Ej: Juan Pérez"
              value={contactName}
              onChange={(e) => setContactName(e.target.value)}
              required={useContactName}
            />
          </div>
        ) : null}

        <div className="space-y-2">
          <Label htmlFor="toNumber">Número al que se marcó</Label>
          <Input
            id="toNumber"
            placeholder="Ej: +1 555-123-4567"
            value={toNumber}
            onChange={(e) => setToNumber(e.target.value)}
            required
          />
        </div>

        <div className="space-y-2">
          <Label htmlFor="fromNumber">Número con que se marcó</Label>
          <Input
            id="fromNumber"
            placeholder="Ej: +1 555-987-6543"
            value={fromNumber}
            onChange={(e) => setFromNumber(e.target.value)}
            required
          />
        </div>

        <Button type="submit" className="w-full" size="lg">
          {editingCall ? (
            <>
              <Save className="mr-2 h-4 w-4" />
              Guardar cambios
            </>
          ) : (
            <>
              <PhoneCall className="mr-2 h-4 w-4" />
              Agregar llamada
            </>
          )}
        </Button>
      </form>
    </div>
  )
}
