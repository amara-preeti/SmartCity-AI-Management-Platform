import { Link } from 'react-router-dom';

export default function ForgotPasswordPage() {
  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-900 via-blue-800 to-slate-900 px-4">
      <div className="w-full max-w-md bg-white rounded-2xl shadow-2xl p-8">
        <h2 className="text-xl font-semibold text-slate-800 mb-2">Reset Password</h2>
        <p className="text-slate-500 text-sm mb-6">Enter your email to receive a reset link.</p>
        <input type="email" className="input-field mb-4" placeholder="your@email.com" />
        <button className="btn-primary w-full">Send Reset Link</button>
        <p className="text-center text-sm text-slate-600 mt-4">
          <Link to="/login" className="text-blue-600 hover:text-blue-700">Back to sign in</Link>
        </p>
      </div>
    </div>
  );
}
