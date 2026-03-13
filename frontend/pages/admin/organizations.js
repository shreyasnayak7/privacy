import { useEffect, useState } from "react";
import { getOrganizations, approveOrganization } from "../../services/api";

export default function Organizations() {

  const [orgs, setOrgs] = useState([]);

  useEffect(() => {
    fetchOrganizations();
  }, []);

  const fetchOrganizations = async () => {
    const res = await getOrganizations();
    setOrgs(res.data);
  };

  const approve = async (id) => {
    await approveOrganization(id);
    fetchOrganizations();
  };

  return (
    <div>

      <h1>Organizations</h1>

      {orgs.map((org) => (
        <div key={org.org_id}>

          <h3>{org.name}</h3>

          <p>Status: {org.approved ? "Approved" : "Pending"}</p>

          {!org.approved && (
            <button onClick={() => approve(org.org_id)}>
              Approve
            </button>
          )}

        </div>
      ))}

    </div>
  );
}