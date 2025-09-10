
export function utcToLocalString(utcIso: string) {
  if (!utcIso) return "";
  const d = new Date(utcIso);
  return d.toLocaleString(); // browser converts to user timezone
}

// Convert the HTML datetime-local input (no timezone) to an ISO string with no change
// (backend expects local IST inputs per your backend design — see note below)
export function localInputToISOString(localVal: string) {
  // localVal is like "2025-09-10T10:00"
  const d = new Date(localVal);
  return d.toISOString(); // converts local time to ISO (UTC offset included)
}
