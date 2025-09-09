export interface Call {
  id: string
  startTime: string
  duration: string
  toNumber: string
  fromNumber: string
  contactName?: string
  useContactName: boolean
  date: string // Formato YYYY-MM-DD para facilitar el agrupamiento por mes
}
