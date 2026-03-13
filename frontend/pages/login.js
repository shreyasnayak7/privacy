import { useState } from "react";
import { loginAdmin } from "../services/api";
import { useRouter } from "next/router";

export default function Login() {
  const router = useRouter();

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = async () => {
    try {
      const res = await loginAdmin({ username, password });

      localStorage.setItem("token", res.data.access_token);

      router.push("/admin/dashboard");
    } catch {
      alert("Login failed");
    }
  };

  return (
    <div>

      <h2>Admin Login</h2>

      <input
        placeholder="Username"
        onChange={(e) => setUsername(e.target.value)}
      />

      <input
        placeholder="Password"
        type="password"
        onChange={(e) => setPassword(e.target.value)}
      />

      <button onClick={handleLogin}>Login</button>

    </div>
  );
}