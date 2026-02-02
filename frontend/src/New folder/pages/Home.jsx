import ApplicationForm from "../components/ApplicationForm";
import LenderList from "../components/LenderList";
import UploadGuidelines from "../components/UploadGuidelines";

export default function Home() {
  return (
    <div>
      <ApplicationForm />
      <LenderList />
      <UploadGuidelines />
    </div>
  );
}
