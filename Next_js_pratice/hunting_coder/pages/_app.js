import Navbar from "@/components/Navbar";
import "@/styles/globals.css";
import Tail from "../components/PaginationComponent"

export default function App({ Component, pageProps }) {
  
  return <>
    <Navbar />
    <Component {...pageProps} />
    <Tail/>
  </>;
}
