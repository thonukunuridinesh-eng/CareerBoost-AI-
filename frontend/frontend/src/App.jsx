import { Routes, Route, Navigate } from 'react-router-dom';
import Layout from './components/Layout.jsx';
import Login from './pages/Login.jsx';
import Register from './pages/Register.jsx';
import Dashboard from './pages/Dashboard.jsx';
import ResumeBuilder from './pages/ResumeBuilder.jsx';
import ATSChecker from './pages/ATSChecker.jsx';
import MockInterview from './pages/MockInterview.jsx';
import CodingPractice from './pages/CodingPractice.jsx';
import AptitudeTest from './pages/AptitudeTest.jsx';
import Jobs from './pages/Jobs.jsx';
import Certificates from './pages/Certificates.jsx';
import Profile from './pages/Profile.jsx';

function Protected({children}) { return localStorage.getItem('access') ? children : <Navigate to="/login" />; }
export default function App(){
  return <Routes>
    <Route path="/login" element={<Login/>}/><Route path="/register" element={<Register/>}/>
    <Route path="/" element={<Protected><Layout/></Protected>}>
      <Route index element={<Dashboard/>}/><Route path="resume" element={<ResumeBuilder/>}/><Route path="ats" element={<ATSChecker/>}/>
      <Route path="interview" element={<MockInterview/>}/><Route path="coding" element={<CodingPractice/>}/><Route path="aptitude" element={<AptitudeTest/>}/>
      <Route path="jobs" element={<Jobs/>}/><Route path="certificates" element={<Certificates/>}/><Route path="profile" element={<Profile/>}/>
    </Route>
  </Routes>
}
