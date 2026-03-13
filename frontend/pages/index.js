import Navbar from "../components/Navbar";

export default function Home() {
  return (
    <div>
      <Navbar />

      <h1>Privacy Preserving Data Sharing Platform</h1>

      <p>Select your role:</p>

      <ul>
        <li>Admin Dashboard</li>
        <li>Organization Node</li>
        <li>User / Researcher</li>
      </ul>
    </div>
  );
}