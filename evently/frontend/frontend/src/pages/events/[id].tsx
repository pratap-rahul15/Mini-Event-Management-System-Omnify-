// src/pages/events/[id].tsx
import { useRouter } from "next/router";
import { useEffect, useState } from "react";
import { getAttendees, registerAttendee, getEvents } from "../../lib/api";
import { utcToLocalString } from "../../lib/time";

export default function EventDetail() {
  const router = useRouter();
  const { id } = router.query;
  const [event, setEvent] = useState<any | null>(null);
  const [attendees, setAttendees] = useState<any[]>([]);
  const [page, setPage] = useState(0);
  const limit = 10;

  useEffect(() => {
    if (!id) return;
    (async () => {
      const res = await getEvents(); // no single GET implemented, so we filter
      const ev = res.data.find((e: any) => String(e.id) === String(id));
      setEvent(ev || null);
      await loadAttendees(0);
    })();
  }, [id]);

  const loadAttendees = async (skipPage = 0) => {
    const res = await getAttendees(Number(id), skipPage * limit, limit);
    setAttendees(res.data);
    setPage(skipPage);
  };

  const handleRegister = async (e: any) => {
    e.preventDefault();
    const form = new FormData(e.target);
    const name = form.get("name") as string;
    const email = form.get("email") as string;
    try {
      await registerAttendee(Number(id), { name, email });
      alert("Registered");
      loadAttendees(page);
    } catch (err: any) {
      alert(err?.response?.data?.detail ?? "Error registering");
    }
  };

  if (!event) return <div className="p-6">Loading...</div>;

  return (
    <div className="max-w-3xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-2">{event.name}</h1>
      <p>📍 {event.location}</p>
      <p>🕒 {utcToLocalString(event.start_time)} → {utcToLocalString(event.end_time)}</p>
      <p>👥 Capacity: {event.max_capacity}</p>

      <section className="mt-6">
        <h2 className="font-semibold">Register</h2>
        <form onSubmit={handleRegister} className="flex gap-2 mt-2">
          <input name="name" placeholder="Your name" className="border p-2" required />
          <input name="email" placeholder="Your email" className="border p-2" type="email" required />
          <button className="bg-green-600 text-white px-3 rounded">Register</button>
        </form>
      </section>

      <section className="mt-6">
        <h2 className="font-semibold">Attendees</h2>
        <ul className="mt-2 space-y-2">
          {attendees.map((a) => (
            <li key={a.id} className="p-2 border rounded">
              <div>{a.name} — {a.email}</div>
              <div className="text-xs text-gray-500">{utcToLocalString(a.registered_at)}</div>
            </li>
          ))}
        </ul>

        <div className="flex gap-2 mt-3">
          <button onClick={() => loadAttendees(Math.max(0, page - 1))} className="px-3 py-1 border">Prev</button>
          <button onClick={() => loadAttendees(page + 1)} className="px-3 py-1 border">Next</button>
        </div>
      </section>
    </div>
  );
}
