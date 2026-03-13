import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000"
});

export const loginAdmin = (data) => API.post("/admin/login", data);

export const getOrganizations = () => API.get("/admin/organizations");

export const approveOrganization = (id) =>
  API.post(`/admin/organizations/${id}/approve`);

export const getJobs = () => API.get("/admin/training-jobs");

export const createJob = (data) =>
  API.post("/admin/training-jobs", data);

export default API;