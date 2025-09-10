// src/pages/index.tsx
import { useEffect, useState } from "react";
import { getEvents } from "../lib/api";
import EventCard from "@/component/EventCard";

export default function HomePage() {
  const [events, setEvents] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    (async () => {
      try {
        const res = await getEvents();
        setEvents(res.data);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    })();
  }, []);

  return (
    <div className="max-w-4xl mx-auto p-6">
      <h1 className="text-2xl font-bold mb-4">Upcoming Events</h1>
      <div className="space-y-4">
        {loading ? (
          <div>Loading...</div>
        ) : events.length === 0 ? (
          <div>No upcoming events</div>
        ) : (
          events.map((e) => <EventCard key={e.id} event={e} />)
        )}
      </div>
    </div>
  );
}
