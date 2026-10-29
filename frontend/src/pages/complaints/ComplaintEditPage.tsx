import { Link, useNavigate, useParams } from 'react-router-dom';
export default function ComplaintEditPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  return (
    <div className="max-w-2xl mx-auto space-y-4">
      <h1 className="text-2xl font-bold text-slate-800">Edit Complaint</h1>
      <div className="card text-center py-10 text-slate-500">
        <p>Edit functionality for complaint <span className="font-mono">{id}</span></p>
        <Link to={`/complaints/${id}`} className="btn-secondary mt-4 inline-block text-sm">Back to Detail</Link>
      </div>
    </div>
  );
}
