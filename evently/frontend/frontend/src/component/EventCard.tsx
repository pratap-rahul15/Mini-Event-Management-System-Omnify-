
import React from "react";
import { utcToLocalString } from "../lib/time";

type Props = {
  event: any;
};

export default function EventCard({ event }: Props) {
  return (
    <div className="p-4 border rounded shadow">
      <h3 className="text-lg font-semibold">{event.name}</h3>
      <p className="text-sm">📍 {event.location}</p>
      <p className="text-sm">🕒 {utcToLocalString(event.start_time)}</p>
      <p className="text-sm">➡️ {utcToLocalString(event.end_time)}</p>
      <p className="text-sm">👥 Capacity: {event.max_capacity}</p>
    </div>
  );
}
