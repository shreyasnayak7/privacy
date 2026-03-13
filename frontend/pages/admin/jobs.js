import { useEffect, useState } from "react";
import { getJobs, createJob } from "../../services/api";

export default function Jobs() {

  const [jobs, setJobs] = useState([]);
  const [modelType, setModelType] = useState("");

  useEffect(() => {
    fetchJobs();
  }, []);

  const fetchJobs = async () => {
    const res = await getJobs();
    setJobs(res.data);
  };

  const submit = async () => {

    await createJob({
      name: "Training Job",
      model_type: modelType,
      training_rounds: 5
    });

    fetchJobs();
  };

  return (
    <div>

      <h1>Training Jobs</h1>

      <input
        placeholder="Model Type"
        onChange={(e) => setModelType(e.target.value)}
      />

      <button onClick={submit}>Create Job</button>

      {jobs.map((job) => (
        <div key={job.job_id}>
          <h3>{job.name}</h3>
          <p>Status: {job.status}</p>
        </div>
      ))}

    </div>
  );
}