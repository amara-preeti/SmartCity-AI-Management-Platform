import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { authService } from '../../services/authService';
import toast from 'react-hot-toast';

export default function RegisterPage() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    full_name: '', email: '', password: '', confirmPassword: '',
    role: 'citizen', phone: '',
  });
  const [isLoading, setIsLoading] = useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (formData.password !== formData.confirmPassword) {
      toast.error('Passwords do not match');
      return;
    }
    setIsLoading(true);
    try {
      await authService.register({
        full_name: formData.full_name,
        email: formData.email,
        password: formData.password,
        role: formData.role,
        phone: formData.phone || undefined,
      });
      toast.success('Account created! Please log in.');
      navigate('/login');
    } catch (err: any) {
      toast.error(err?.response?.data?.detail || 'Registration failed');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-900 via-blue-800 to-slate-900 px-4 py-8">
      <div className="w-full max-w-md">
        <div className="text-center mb-6">
          <h1 className="text-2xl font-bold text-white">Create Account</h1>
          <p className="text-blue-200 text-sm mt-1">Join the SmartCity Platform</p>
        </div>
        <div className="bg-white rounded-2xl shadow-2xl p-8">
          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="label">Full Name</label>
              <input name="full_name" type="text" required value={formData.full_name}
                onChange={handleChange} className="input-field" placeholder="Your full name" />
            </div>
            <div>
              <label className="label">Email</label>
              <input name="email" type="email" required value={formData.email}
                onChange={handleChange} className="input-field" placeholder="you@example.com" />
            </div>
            <div>
              <label className="label">Phone (optional)</label>
              <input name="phone" type="tel" value={formData.phone}
                onChange={handleChange} className="input-field" placeholder="+91 XXXXX XXXXX" />
            </div>
            <div>
              <label className="label">Role</label>
              <select name="role" value={formData.role} onChange={handleChange} className="input-field">
                <option value="citizen">Citizen</option>
                <option value="officer">Department Officer</option>
                <option value="emergency">Emergency Responder</option>
              </select>
            </div>
            <div>
              <label className="label">Password</label>
              <input name="password" type="password" required value={formData.password}
                onChange={handleChange} className="input-field" placeholder="Minimum 8 characters" minLength={8} />
            </div>
            <div>
              <label className="label">Confirm Password</label>
              <input name="confirmPassword" type="password" required value={formData.confirmPassword}
                onChange={handleChange} className="input-field" placeholder="Repeat password" />
            </div>
            <button type="submit" disabled={isLoading} className="btn-primary w-full py-2.5">
              {isLoading ? 'Creating Account...' : 'Create Account'}
            </button>
          </form>
          <p className="text-center text-sm text-slate-600 mt-4">
            Already have an account?{' '}
            <Link to="/login" className="text-blue-600 font-medium hover:text-blue-700">Sign in</Link>
          </p>
        </div>
      </div>
    </div>
  );
}
