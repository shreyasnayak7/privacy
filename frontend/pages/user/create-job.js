import { useState } from "react";
import { createJob } from "../../services/api";

export default function CreateJob() {

  const [modelType, setModelType] = useState("");

  const submit = async () => {

    await createJob({
      name: "User Training Job",
      model_type: modelType,
      training_rounds: 5
    });

    alert("Job Created");
  };

  return (
    <div>

      <h1>Create Training Job</h1>

      <input
        placeholder="Model Type"
        onChange={(e) => setModelType(e.target.value)}
      />

      <button onClick={submit}>Create</button>

    </div>
  );
}