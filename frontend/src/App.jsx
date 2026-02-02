import { BrowserRouter, Routes, Route } from "react-router-dom";
import Layout from "./pages/Layout";
import ApplicationForm from "./pages/ApplicationForm";
import Lenders from "./pages/Lenders";
import AddRule from "./pages/AddRule";
import UploadGuidelines from "./pages/UploadGuidelines";
import Underwriting from "./pages/Underwriting";
import Results from "./pages/Results";
import ApplicationDetail from "./pages/ApplicationDetail";
import ResultsHome from "./pages/ResultsHome";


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
          <Route path="/results" element={<ResultsHome />} />
          <Route path="/results/:applicationId" element={<Results />} />
          <Route path="/application-detail" element={<ApplicationDetail />} />

        </Routes>
      </Layout>
    </BrowserRouter>
  );
}
