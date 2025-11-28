import React, {useState} from 'react';
import api from '../API/axios';
import { useNavigate } from "react-router-dom";

export default function Login(){
  const [identifier, setIdentifier] = useState('');
  const [password, setPassword] = useState('');
  const [error,setError] = useState(null);
  const navigate = useNavigate();

  const submit = async (e) => {
    e.preventDefault();
    try {
      const res = await api.post('/api/auth/login', { identifier, password });
      const { access_token } = res.data;
      localStorage.setItem('access_token', access_token);
      navigate('/users');
    } catch (err) {
      setError(err.response?.data?.detail || 'Login failed');
    }
  };

  return (
    <div style={{padding:20}}>
      <h2>Login</h2>
      <form onSubmit={submit}>
        <div><input placeholder="Email or Phone" value={identifier} onChange={e=>setIdentifier(e.target.value)} /></div>
        <div><input type="password" placeholder="Password" value={password} onChange={e=>setPassword(e.target.value)} /></div>
        <div><button type="submit">Login</button></div>
        {error && <div style={{color:'red'}}>{error}</div>}
      </form>
    </div>
  )
}
