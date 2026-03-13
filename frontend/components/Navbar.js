import Link from "next/link";

export default function Navbar() {
  return (
    <nav style={{ padding: 20, background: "#eee" }}>
      <Link href="/">Home</Link> |{" "}
      <Link href="/admin/dashboard">Admin</Link> |{" "}
      <Link href="/organization/dashboard">Organization</Link> |{" "}
      <Link href="/user/dashboard">User</Link>
    </nav>
  );
}