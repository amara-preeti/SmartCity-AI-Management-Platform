import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import toast from 'react-hot-toast';
import { authService } from '../../services/authService';

export default function ForgotPasswordPage() {
  const [email, setEmail] = useState('');
  const [submitting, setSubmitting] = useState(false);
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email.trim()) return;
    setSubmitting(true);
    try {
      await authService.requestPasswordReset(email.trim());
      setSubmitted(true);
      toast.success('If the account exists, a password reset link has been sent.');
    } catch {
      toast.error('Unable to process password reset request.');
    } finally {
      setSubmitting(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-900 via-blue-800 to-slate-900 px-4">
      <div className="w-full max-w-md bg-white rounded-2xl shadow-2xl p-8">
        <h2 className="text-xl font-semibold text-slate-800 mb-2">Reset Password</h2>
        <p className="text-slate-500 text-sm mb-6">Enter your email to receive a reset link.</p>
        {submitted ? (
          <div className="rounded-lg bg-green-50 border border-green-200 p-4 text-sm text-green-800 mb-4">
            Check your inbox for instructions to reset your password.
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="space-y-4">
            <input
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="input-field"
              placeholder="your@email.com"
            />
            <button type="submit" disabled={submitting} className="btn-primary w-full">
              {submitting ? 'Sending...' : 'Send Reset Link'}
            </button>
          </form>
        )}
        <p className="text-center text-sm text-slate-600 mt-4">
          <Link to="/login" className="text-blue-600 hover:text-blue-700">Back to sign in</Link>
        </p>
      </div>
    </div>
  );
}
