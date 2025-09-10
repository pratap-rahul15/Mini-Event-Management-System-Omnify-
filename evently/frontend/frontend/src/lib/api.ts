import axios from "axios";

const API = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000",
  headers: { "Content-Type": "application/json" },
});

export async function getEvents() {
  return API.get("/events/");
}

export async function createEvent(payload: any) {
  return API.post("/events/", payload);
}

export async function registerAttendee(eventId: number, payload: any) {
  return API.post(`/events/${eventId}/register`, payload);
}

export async function getAttendees(eventId: number, skip = 0, limit = 10) {
  return API.get(`/events/${eventId}/attendees?skip=${skip}&limit=${limit}`);
}

export default API;
