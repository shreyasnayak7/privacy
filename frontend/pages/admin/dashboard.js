import Navbar from "../../components/Navbar";

export default function AdminDashboard() {
  return (
    <div>
      <Navbar />

      <h1>Admin Dashboard</h1>

      <ul>
        <li>
          <a href="/admin/organizations">Manage Organizations</a>
        </li>

        <li>
          <a href="/admin/jobs">Training Jobs</a>
        </li>

        <li>
          <a href="/admin/logs">Audit Logs</a>
        </li>
      </ul>

    </div>
  );
}