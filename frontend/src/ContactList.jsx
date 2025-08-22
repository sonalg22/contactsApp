//component for rendering contacts

import react from "react";

const ContactList = ({contacts}) => {
    return <div>
        <h2>Contacts</h2>
        <table>
            <thread>
                <tr>First Name</tr>
                <tr>Last Name</tr>
                <tr>Email</tr>
                <tr>Phone Number</tr>
                <tr>Actions</tr>
            </thread>
            <body>
                {contacts.map((contact) => (
                    <tr key={contact.id}>
                        <td>{contact.firstName}</td>
                        <td>{contact.lastName}</td>
                        <td>{contact.email}</td>
                        <td>{contact.phoneNumber}</td>
                        <td>
                            <button>Update</button>
                            <button>Delete</button>
                        </td>
                    </tr>
                ))}
            </body>
        </table>
    </div>
}

export default ContactList