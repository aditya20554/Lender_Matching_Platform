import { BrowserRouter, Routes, Route } from "react-router-dom";
import Layout from "./pages/Layout";
import ApplicationForm from "./pages/ApplicationForm";
import Lenders from "./pages/Lenders";
import AddRule from "./pages/AddRule";
import UploadGuidelines from "./pages/UploadGuidelines";
import Underwriting from "./pages/Underwriting";
import Results from "./pages/Results";

export default function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<ApplicationForm />} />
          <Route path="/lenders" element={<Lenders />} />
          <Route path="/rules" element={<AddRule />} />
          <Route path="/guidelines" element={<UploadGuidelines />} />
          <Route path="/underwriting/:applicationId" element={<Underwriting />} />
          <Route path="/results/:applicationId" element={<Results />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  );
}
