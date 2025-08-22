import './App.css';
import{ useState, useEffect } from 'react'
import ContactList from './ContactList';
import ContactForm from './ContactForm';

function App() {

  //set up a state to store our contact
  const[contacts, setContacts] = useState([])

  //loads contacts once website loads
  useEffect(() => {
    fetchContacts()
  }, [])

  //function asynch -- sends a request to BE to get contacts
  const fetchContacts = async () => {
    //sends a get request to contacts endpoint
    const response = await fetch("http://127.0.0.1:5000/contacts")
    const data = await response.json()
    setContacts(data.contacts)
    console.log(data.contacts)
  }



  return <><ContactList contacts={contacts} />
  <ContactForm />
  </>
}

export default App
