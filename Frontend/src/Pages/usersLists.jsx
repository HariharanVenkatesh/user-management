import React, {useEffect, useState} from 'react';
import api from '../API/axios';
import { useNavigate } from "react-router-dom";

function getAuthHeader(){
  const token = localStorage.getItem('access_token');
  return { Authorization: `Bearer ${token}` };
}

export default function UsersList(){
  const [users, setUsers] = useState([]);
  const [q, setQ] = useState('');
  const navigate = useNavigate();

  useEffect(()=>{ fetchUsers(); }, []);

  const fetchUsers = async () => {
    try {
      const res = await api.get(`/api/users?q=${encodeURIComponent(q)}`, { headers: getAuthHeader() });
      setUsers(res.data);
    } catch (err) {
      if (err.response?.status === 401) {
        alert("Session expired. Please login again.");
        navigate('/');
      } else {
        console.error(err);
      }
    }
  };

  const handleDelete = async (id) => {
    if (!window.confirm("Delete user?")) return;
    await api.delete(`/api/users/${id}`, { headers: getAuthHeader() });
    fetchUsers();
  };

  return (
    <div style={{padding:20}}>
      <h2>Users</h2>
      <div>
        <input placeholder="Search name or email" value={q} onChange={e=>setQ(e.target.value)} />
        <button onClick={()=>fetchUsers()}>Search</button>
      </div>
      <table border="1" style={{marginTop:10, width:'100%'}}>
        <thead><tr><th>Id</th><th>Name</th><th>Email</th><th>State</th><th>City</th><th>Actions</th></tr></thead>
        <tbody>
          {users.map(u=>(
            <tr key={u.id}>
              <td>{u.id}</td>
              <td>{u.name}</td>
              <td>{u.email}</td>
              <td>{u.state}</td>
              <td>{u.city}</td>
              <td>
                <button onClick={()=>alert('Edit flow - implement as needed')}>Edit</button>
                <button onClick={()=>handleDelete(u.id)}>Delete</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
