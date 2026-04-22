import HomePage from "./pages/HomePage";
import AdminPage from "./pages/AdminPage";
import "./styles/app.css";

function App() {
  if (window.location.pathname.startsWith("/admin")) {
    return <AdminPage />;
  }

  return <HomePage />;
}

export default App;
