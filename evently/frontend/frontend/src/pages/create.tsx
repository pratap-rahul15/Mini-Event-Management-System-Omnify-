
import { useForm } from "react-hook-form";
import { createEvent } from "../lib/api";
import { localInputToISOString } from "../lib/time";
import { useRouter } from "next/router";

type FormData = {
  name: string;
  location: string;
  start_time: string;
  end_time: string;
  max_capacity: number;
};

export default function Create() {
  const { register, handleSubmit } = useForm<FormData>();
  const router = useRouter();

  const onSubmit = async (data: FormData) => {
    try {
      // You can send raw local datetime or ISO — match your backend
      const payload = {
        ...data,
        // If your backend expects ISO with offset:
        start_time: localInputToISOString(data.start_time),
        end_time: localInputToISOString(data.end_time),
        max_capacity: Number(data.max_capacity),
      };
      await createEvent(payload);
      alert("Event created");
      router.push("/");
    } catch (err: any) {
      alert(err?.response?.data?.detail ?? "Error creating event");
    }
  };

  return (
    <div className="max-w-lg mx-auto p-6">
      <h1 className="text-xl font-bold mb-4">Create Event</h1>
      <form onSubmit={handleSubmit(onSubmit)} className="space-y-3">
        <input {...register("name", { required: true })} placeholder="Name" className="w-full p-2 border" />
        <input {...register("location")} placeholder="Location" className="w-full p-2 border" />
        <label>Start time</label>
        <input {...register("start_time", { required: true })} type="datetime-local" className="w-full p-2 border" />
        <label>End time</label>
        <input {...register("end_time", { required: true })} type="datetime-local" className="w-full p-2 border" />
        <input {...register("max_capacity", { required: true, valueAsNumber: true })} type="number" placeholder="Max capacity" className="w-full p-2 border" />
        <button type="submit" className="px-4 py-2 bg-blue-600 text-white rounded">Create</button>
      </form>
    </div>
  );
}
