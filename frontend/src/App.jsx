import { useEffect, useState } from "react";
import { supabase } from "./lib/supabaseClient";

import "./App.css";

function Form() {

  const [errorMsg, setErrorMsg] = useState('');
  async function Signup(event) {
    event.preventDefault();
    const form = event.target;
    const formData = new FormData(form);
    const email = formData.get("email");
    const password = formData.get("password");
    const { data, error } = await supabase.auth.signUp({
      email: email,
      password: password,
    });
      
    if (error !== null){
      setErrorMsg(error.message);
    }
  }

  return (
    <>
      <div>
        <form onSubmit={Signup}>
          <label>
            Email :
            <input name="email" type="email" />
          </label>
          <label>
            <br />
            Password :
            <input name="password" type="password" />
          </label>{" "}
          <br />
          <button type="submit">Sign up</button>
          <p>
            {errorMsg}
          </p>
        </form>
      </div>
    </>
  );
}

export default Form;
