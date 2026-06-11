import { Outlet, NavLink, useNavigate } from 'react-router-dom';
import { BrainCircuit, FileText, Gauge, Mic, Code2, Trophy, Briefcase, Award, User } from 'lucide-react';
const links=[['/','Dashboard',Gauge],['/resume','Resume',FileText],['/ats','ATS',BrainCircuit],['/interview','Interview',Mic],['/coding','Coding',Code2],['/aptitude','Aptitude',Trophy],['/jobs','Jobs',Briefcase],['/certificates','Certificates',Award],['/profile','Profile',User]];
export default function Layout(){ const nav=useNavigate(); const out=()=>{localStorage.clear();nav('/login')}; return <div className="min-h-screen md:flex">
  <aside className="bg-slate-950 text-white md:w-72 p-5"><h1 className="text-2xl font-black mb-6">CareerBoost AI</h1><nav className="grid gap-2">{links.map(([to,label,Icon])=><NavLink key={to} to={to} end={to==='/'} className={({isActive})=>`flex items-center gap-3 rounded-xl px-4 py-3 ${isActive?'bg-blue-600':'hover:bg-slate-800'}`}><Icon size={18}/>{label}</NavLink>)}<button onClick={out} className="mt-4 rounded-xl bg-red-500 px-4 py-3 text-left font-semibold">Logout</button></nav></aside>
  <main className="flex-1 p-4 md:p-8"><Outlet/></main></div> }
