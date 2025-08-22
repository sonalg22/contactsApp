//component to create contacts
import {useState} from "react"

const ContactForm = ({}) => {
    //need to store our state to submit that to the API
    const [firstName, setFirstName] = useState("")
    const [lastName, setLastName] = useState("")
    const [email, setEmail] = useState("")
    const [phoneNumber, setPhoneNumber] = useState("")

    //function for submiting contact once you click the button at the end
    const onSubmit = async (e) => {
        e.preventDefault()

        //post req needs to be set up
        const data = {
            firstName,
            lastName,
            email,
            phoneNumber
        }

        //specificy the url
        const url = "http://http://127.0.0.1:5000/create_contact"
        //set up options for request
        const options = {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        }

        //send req
        const response = await fetch(url, options)
        if(response.status != 201 && response.status != 200) {
            const message = await response.json()
            alert(message.message)
        } else {
            //sucess!
        }
    }

    //returns a form; submits form when submit is clicked
    return<form onSubmit={onSubmit}>
        <div>
            <label htmlFor="firstName">First Name:</label>
            <input 
                type="text" 
                id="firstName" 
                value={firstName} 
                onChange={(e) => setFirstName(e.target.value)} />
        </div>

                <div>
            <label htmlFor="lastName">Last Name:</label>
            <input 
                type="text" 
                id="lastName" 
                value={lastName} 
                onChange={(e) => setLastName(e.target.value)} />
        </div>

        <div>
            <label htmlFor="email">Email:</label>
            <input 
                type="text" 
                id="email" 
                value={email} 
                onChange={(e) => setEmail(e.target.value)} />
        </div>

        <div>
            <label htmlFor="phoneNumber">Phone Number:</label>
            <input 
                type="text" 
                id="firphoneNumberstName" 
                value={phoneNumber} 
                onChange={(e) => setPhoneNumber(e.target.value)} />
        </div>
        <button type="submit">Create Contact</button>
    </form>
}

export default ContactForm